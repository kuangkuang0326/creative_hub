import { spawn } from 'node:child_process'

const children = [
  spawn('pnpm', ['dev:web'], { stdio: 'inherit' }),
  spawn('pnpm', ['upload-server'], { stdio: 'inherit' })
]

let shuttingDown = false

function shutdown(signal, exitCode = 0) {
  if (shuttingDown) return
  shuttingDown = true

  for (const child of children) {
    if (!child.killed) child.kill(signal)
  }

  process.exitCode = exitCode
}

for (const child of children) {
  child.on('error', error => {
    console.error(error)
    shutdown('SIGTERM', 1)
  })

  child.on('exit', (code, signal) => {
    if (shuttingDown) return
    shutdown('SIGTERM', code ?? (signal ? 1 : 0))
  })
}

process.on('SIGINT', () => shutdown('SIGINT'))
process.on('SIGTERM', () => shutdown('SIGTERM'))
