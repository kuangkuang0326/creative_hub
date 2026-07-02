# CreativeHub 创意作品展示平台

CreativeHub 是一个面向数字媒体技术、视觉传达、UI 设计等专业学生的创意作品展示与社区交流平台。项目严格按照课程设计文档实现，包含前台展示区和创作者中心两部分。

## 技术栈

- Vue 3 + Composition API
- Vite
- Vue Router 4
- Pinia + pinia-plugin-persistedstate
- axios
- Element Plus
- Mock 数据 + localStorage 持久化

## 已实现功能

- 用户注册 / 登录 / 退出
- 首页作品瀑布流展示、分类入口、排序和加载更多
- 作品详情页：多图展示、缩略图、全屏查看、浏览量自动增加
- 点赞、收藏、评论、关注
- 分类页、标签页、搜索结果页、用户主页、排行榜、关于页
- 创作者中心仪表盘：总作品、浏览量、获赞、粉丝、点赞率、互动率
- 作品管理：搜索、分类筛选、状态筛选、排序、分页、编辑、删除
- 上传作品：标题、描述、分类、标签、多图 Base64、工具、多状态保存
- 编辑作品、草稿箱、个人设置

## 页面清单

前台页面：`/`、`/work/:id`、`/category/:id`、`/tag/:name`、`/search`、`/user/:id`、`/ranking`、`/about`

后台页面：`/login`、`/dashboard`、`/manage/works`、`/upload`、`/edit/:id`、`/drafts`、`/settings`

## 运行方式

```bash
cd creativehub
npm install
npm run dev
```

如果使用本机 pnpm：

```bash
pnpm install
pnpm dev
```

演示账号：

```text
user1@creativehub.edu
123456
```

## 构建验证

```bash
npm run build
```

在当前 Codex 环境中已使用本地 Vite CLI 完成生产构建验证。

## 目录结构

```text
creativehub/
├── public/
├── src/
│   ├── api/
│   ├── assets/
│   ├── components/
│   ├── mock/
│   ├── router/
│   ├── stores/
│   ├── utils/
│   └── views/
├── index.html
├── package.json
└── vite.config.js
```

## 课程设计技术点对应

- 实验1：仪表盘完成浏览量统计、平均点赞率、互动率、粉丝增长率计算
- 实验2：用户主页、动态路由、作品集布局、作品详情页
- 实验3：互动 store 中预留最佳作品投票数据与 `voteWork`
- 实验4：热门作品排行、人气创作者排行
- 实验5：草稿箱和发布状态管理
- 实验6：后台管理表格、表单验证、统计面板
- 实验7：作品详情说明、分类标签、评论系统
