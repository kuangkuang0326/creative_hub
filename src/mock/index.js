const now = Date.now()
const workImage = '/images/testimg.png'
const palette = ['#3498DB', '#E74C3C', '#2C3E50', '#16A085', '#8E44AD', '#F39C12', '#1ABC9C', '#34495E']

function avatarData(name, index) {
  const color = palette[index % palette.length]
  const svg = `
    <svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">
      <rect width="160" height="160" rx="80" fill="${color}"/>
      <circle cx="118" cy="34" r="28" fill="rgba(255,255,255,.18)"/>
      <text x="80" y="96" text-anchor="middle" fill="#fff" font-family="Arial, Microsoft YaHei, sans-serif" font-size="54" font-weight="700">${name.slice(0, 1)}</text>
    </svg>`
  return `data:image/svg+xml;charset=UTF-8,${encodeURIComponent(svg)}`
}

export const categories = [
  { id: 1, name: 'UI设计', icon: 'Monitor', description: '界面、交互和产品体验设计', worksCount: 0 },
  { id: 2, name: '平面设计', icon: 'Picture', description: '海报、版式、品牌视觉', worksCount: 0 },
  { id: 3, name: '插画', icon: 'Brush', description: '数字绘画、角色和场景插画', worksCount: 0 },
  { id: 4, name: '摄影', icon: 'Camera', description: '人像、校园、商业摄影', worksCount: 0 },
  { id: 5, name: '3D设计', icon: 'Box', description: '建模、渲染和空间视觉', worksCount: 0 },
  // { id: 6, name: 'unity', icon: 'VideoCamera', description: '短片、广告和动态影像', worksCount: 0 }
]

export const users = Array.from({ length: 10 }, (_, index) => {
  const id = index + 1
  return {
    id,
    username: ['张冰艳', '许安', '陈岚', '周祺', '苏眠', '顾北', '唐一', '叶青', '何洛', '沈星'][index],
    email: `user${id}@creativehub.edu`,
    password: '123456',
    avatar: avatarData(['张冰艳', '许安', '陈岚', '周祺', '苏眠', '顾北', '唐一', '叶青', '何洛', '沈星'][index], index),
    bio: ['专注产品体验与界面叙事', '喜欢用海报记录校园生活', '插画与视觉实验爱好者', '摄影记录者', '三维场景练习中'][index % 5],
    skills: [['Figma', 'AE'], ['Photoshop', '版式'], ['Procreate', '插画'], ['Lightroom', '摄影'], ['Blender', 'C4D']][index % 5],
    website: `https://creativehub.edu/u/${id}`,
    worksCount: 0,
    likesCount: 0,
    viewsCount: 0,
    followersCount: 8 + index * 3,
    followingCount: 5 + index,
    createTime: now - index * 86400000 * 8,
    lastLogin: now - index * 3600000
  }
})

const titles = [
  '校园活动 App 视觉重构', '春日音乐节海报系列', '星际旅人角色插画', '光影里的图书馆',
  '未来教室 3D 场景', '社团招新短片包装', '毕业展览导视系统', '城市情绪插画组',
  '咖啡品牌视觉手册', '实验影像剪辑练习', '课程表小程序界面', '校园市集摄影企划',
  '国潮包装设计', '低多边形空间练习', '学习社区信息架构', '环保主题动态海报',
  '数字媒体节主视觉', '虚拟展厅渲染', '人像摄影色彩研究', '手账工具 UI 套件',
  '社交产品动效实验', '山城旅行摄影志', '公益海报字体研究', '虚拟偶像设定集',
  '校园导航交互地图', '独立书店品牌提案', '海边音乐短片剪辑', '桌面组件视觉探索',
  '实验室开放日导览', '旧物再生包装计划', '运动社群数据看板', '雨夜街区插画练习',
  '毕业影像色彩脚本', '陶艺课程预约界面', '城市公共座椅建模', '个人作品集首页改版'
]

const descriptions = [
  '围绕真实校园使用场景完成的信息层级整理，重点优化首页路径、报名流程和活动状态反馈。',
  '用高饱和色块和手写字体表达春季校园音乐节的年轻气质，形成主视觉与延展物料。',
  '角色设定来自科幻旅行主题，尝试把硬表面装备与柔和人物情绪结合起来，并补充了背包、通讯器和旅行徽章等细节。',
  '拍摄图书馆不同时间段的自然光变化，用低对比色调保留安静的学习氛围。',
  '以未来教育空间为题完成建模、材质和灯光，强调模块化家具、沉浸式屏幕和可移动讨论区。',
  '为社团招新制作 30 秒短片包装，包含片头、转场、字幕条和片尾动效。',
  '从导视系统的字体、箭头、色彩和空间距离出发，整理一套适合毕业展览现场使用的视觉规范。',
  '使用连续插画记录城市中的天气、通勤、夜市和独处场景，重点练习情绪化配色和画面节奏。'
]

const defaultCoverWidth = 2558
const defaultCoverHeight = 1536

const tagPool = ['校园', '作品集', '品牌', '动效', '视觉', '交互', '排版', '角色', '空间', '摄影', '短片', '求职']
const tools = ['Photoshop','相机', 'Illustrator', 'Figma', 'After Effects', 'Premiere', 'Blender', 'Procreate', 'Lightroom']

export const works = titles.map((title, index) => {
  const id = 101 + index
  const category = categories[index % categories.length]
  const author = users[index % users.length]
  return {
    id,
    title,
    description: descriptions[index % descriptions.length],
    categoryId: category.id,
    categoryName: category.name,
    tags: [tagPool[index % tagPool.length], tagPool[(index + 3) % tagPool.length], tagPool[(index + 6) % tagPool.length]],
    images: [workImage, workImage],
    videos: [],
    coverImage: workImage,
    coverVideo: '',
    mediaType: 'image',
    coverRatio: `${defaultCoverWidth} / ${defaultCoverHeight}`,
    coverRatioValue: defaultCoverWidth / defaultCoverHeight,
    imageMetas: [
      {
        src: workImage,
        width: defaultCoverWidth,
        height: defaultCoverHeight,
        ratio: `${defaultCoverWidth} / ${defaultCoverHeight}`,
        ratioValue: defaultCoverWidth / defaultCoverHeight
      }
    ],
    videoMetas: [],
    toolsUsed: [tools[index % tools.length], tools[(index + 2) % tools.length]],
    authorId: author.id,
    authorName: author.username,
    authorAvatar: author.avatar,
    views: 180 + index * 73,
    likes: 24 + index * 7,
    collects: 8 + index * 3,
    comments: index % 6,
    status: index % 9 === 0 ? 'draft' : 'published',
    createTime: now - index * 86400000 * 2,
    updateTime: now - index * 86400000,
    publishTime: now - index * 86400000 * 2
  }
})

export const comments = works.slice(0, 12).map((work, index) => {
  const user = users[(index + 2) % users.length]
  return {
    id: 500 + index,
    workId: work.id,
    userId: user.id,
    userName: user.username,
    userAvatar: user.avatar,
    content: ['构图很完整，色彩也很舒服。', '这个项目说明很适合作品集展示。', '细节处理漂亮，想学习一下流程。'][index % 3],
    createTime: now - index * 7200000
  }
})

export function seedAll() {
  const seededWorks = works.map(work => ({ ...work }))
  const seededUsers = users.map(user => {
    const userWorks = seededWorks.filter(work => work.authorId === user.id)
    return {
      ...user,
      worksCount: userWorks.length,
      likesCount: userWorks.reduce((sum, work) => sum + work.likes, 0),
      viewsCount: userWorks.reduce((sum, work) => sum + work.views, 0)
    }
  })
  const seededCategories = categories.map(category => ({
    ...category,
    worksCount: seededWorks.filter(work => work.categoryId === category.id && work.status === 'published').length
  }))
  return { works: seededWorks, users: seededUsers, categories: seededCategories, comments: comments.map(comment => ({ ...comment })) }
}
