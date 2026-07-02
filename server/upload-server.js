import 'dotenv/config'
import dotenv from 'dotenv'
import express from 'express'
import multer from 'multer'
import OSS from 'ali-oss'
import crypto from 'node:crypto'
import path from 'node:path'

dotenv.config({ path: '.env.local' })

const app = express()
const port = Number(process.env.UPLOAD_SERVER_PORT || 5174)
const publicBaseUrl = (process.env.OSS_PUBLIC_BASE_URL || '').replace(/\/$/, '')
const endpoint = process.env.OSS_ENDPOINT
const region = endpoint?.split('.')?.[0]

const requiredEnv = [
  'OSS_ENDPOINT',
  'OSS_BUCKET',
  'OSS_PUBLIC_BASE_URL',
  'OSS_ACCESS_KEY_ID',
  'OSS_ACCESS_KEY_SECRET'
]

function assertEnv() {
  const missing = requiredEnv.filter(key => !process.env[key])
  if (missing.length) {
    throw new Error(`缺少 OSS 配置：${missing.join(', ')}`)
  }
}

assertEnv()

const client = new OSS({
  region,
  endpoint,
  bucket: process.env.OSS_BUCKET,
  accessKeyId: process.env.OSS_ACCESS_KEY_ID,
  accessKeySecret: process.env.OSS_ACCESS_KEY_SECRET,
  secure: true
})

const uploadVideo = multer({
  storage: multer.memoryStorage(),
  limits: {
    fileSize: 500 * 1024 * 1024
  },
  fileFilter(_req, file, callback) {
    if (!file.mimetype?.startsWith('video/')) {
      callback(new Error('只能上传视频文件'))
      return
    }
    callback(null, true)
  }
})

const uploadImage = multer({
  storage: multer.memoryStorage(),
  limits: {
    fileSize: 10 * 1024 * 1024
  },
  fileFilter(_req, file, callback) {
    if (!file.mimetype?.startsWith('image/')) {
      callback(new Error('只能上传图片文件'))
      return
    }
    callback(null, true)
  }
})

app.use((req, res, next) => {
  res.setHeader('Access-Control-Allow-Origin', '*')
  res.setHeader('Access-Control-Allow-Methods', 'POST, OPTIONS')
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type')
  if (req.method === 'OPTIONS') {
    res.sendStatus(204)
    return
  }
  next()
})

app.get('/api/health', (_req, res) => {
  res.json({ ok: true })
})

async function putToOss(file, { folder, defaultExt }) {
  const ext = path.extname(file.originalname) || defaultExt
  const day = new Date().toISOString().slice(0, 10).replaceAll('-', '/')
  const filename = `${Date.now()}-${crypto.randomBytes(6).toString('hex')}${ext}`
  const objectKey = `creativehub/${folder}/${day}/${filename}`

  await client.put(objectKey, file.buffer, {
    headers: {
      'Content-Type': file.mimetype
    }
  })

  return {
    url: `${publicBaseUrl}/${objectKey}`,
    key: objectKey,
    name: file.originalname,
    size: file.size,
    mimeType: file.mimetype
  }
}

app.post('/api/upload/video', uploadVideo.single('video'), async (req, res) => {
  try {
    if (!req.file) {
      res.status(400).json({ message: '请选择视频文件' })
      return
    }
    res.json(await putToOss(req.file, { folder: 'videos', defaultExt: '.mp4' }))
  } catch (error) {
    res.status(500).json({ message: error.message || '视频上传失败' })
  }
})

app.post('/api/upload/image', uploadImage.single('image'), async (req, res) => {
  try {
    if (!req.file) {
      res.status(400).json({ message: '请选择图片文件' })
      return
    }
    res.json(await putToOss(req.file, { folder: 'images', defaultExt: '.jpg' }))
  } catch (error) {
    res.status(500).json({ message: error.message || '图片上传失败' })
  }
})

app.use((error, _req, res, _next) => {
  res.status(400).json({ message: error.message || '请求失败' })
})

app.listen(port, () => {
  console.log(`Upload server ready: http://[::1]:${port}`)
})
