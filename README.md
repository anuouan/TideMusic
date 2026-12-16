# TideMusic

仿汽水音乐的 uni-app Demo（小程序优先架构）。

## 快速开始

### 1. 启动音乐源

音乐源项目已内置在 `music-api/`（`@neteasecloudmusicapienhanced/api` v4.32.0）。

双击 `start-music-api.bat`（或手动）：

```bash
cd music-api
HOST=0.0.0.0 PORT=3001 npm start
```

### 2. 真机调试（USB 反向代理，推荐）

手机 USB 连接电脑、开启 USB 调试，然后双击 `start-device-debug.bat`。

它等价于：

```bash
adb reverse tcp:3001 tcp:3001
```

这样手机访问 `http://127.0.0.1:3001` 就能连到电脑上的音乐源，**不依赖 WiFi**。

> 拔插 USB / 重启 adb 后需要重新执行。

### 3. 运行 App

用 HBuilderX 打开本项目，运行到手机。

## 配置

`config.js` 里切换 API 地址：

| 场景 | baseApi |
|---|---|
| App 真机（USB） | `http://127.0.0.1:3001` |
| H5 / 微信开发者工具 | `http://192.168.5.26:3001` |
| 小程序真机 | 需 HTTPS + ICP 备案域名 |

## 目录结构

```
├─ pages/                 # tabBar 页面（主包）
│  ├─ discovery/          # 发现：双列瀑布（真实数据）
│  ├─ square/             # 广场（占位）
│  ├─ playing/            # 播放页
│  ├─ library/            # 歌单（占位）
│  └─ me/                 # 我的（占位）
├─ packageDetail/         # 分包：歌单/专辑/歌手详情
├─ packageSearch/         # 分包：搜索
├─ packageUser/           # 分包：历史/下载/收藏/登录
├─ packageStatic/         # 分包：模式/会员/社区/AI 静态页
├─ components/            # easycom 组件（用量见下）
│  ├─ tab-bar/            # 汽水式底栏（中央圆形播放键）
│  ├─ song-item/          # 歌曲行
│  ├─ playlist-card/      # 歌单卡
│  ├─ waterfall-card/     # 瀑布流卡
│  ├─ page-header/        # 页头（返回 + 标题 + 右侧插槽）
│  └─ empty-state/        # 空态 / loading / 错误
├─ stores/                # 状态（Vue 响应式单例）
│  ├─ player.js           # 播放队列/进度/模式
│  └─ library.js          # 历史播放 / 我喜欢的（本地持久化）
├─ api/                   # 按业务域拆分
│  ├─ request.js          # 请求核心（cookie 登录态）
│  ├─ discovery.js  search.js  song.js
│  ├─ playlist.js  artist.js  album.js  comment.js
│  └─ index.js            # 统一出口
├─ composables/
│  └─ useAsyncData.js     # 通用 loading/error/重试
├─ utils/
│  ├─ audio.js            # 音频引擎封装（跨端）
│  └─ format.js           # 播放量/时长/歌手格式化
├─ music-api/             # ⭐ 音乐源（NetEase API，独立 Node 服务）
├─ config.js              # 环境配置（baseApi）
└─ static/tab/            # tabBar 图标（gen_icons.py 可重新生成）
```

## 模块化约定

| 层 | 规则 |
|---|---|
| `components/` | 必须 `components/名称/名称.vue`，easycom 自动注册，页面不写 import |
| `api/` | 纯 JS，不依赖 Vue/uni；页面按业务域引入 |
| `stores/` | 模块级响应式单例，页面通过 `useXxxStore()` 取 |
| `composables/` | 通用组合式逻辑，不碰 UI |
| `utils/` | 无状态工具；跨端差异（`#ifdef`）只在这里 |

## 设计文档

见 `docs/`（已排除出 git）：

- `01-功能盘点.md` — 汽水音乐全功能盘点与取舍
- `02-技术方案.md` — 技术选型与关键实现
- `03-实施计划.md` — 里程碑
- `04-跨端模块化架构.md` — 小程序优先的模块化方案
- `05-音乐源配置.md` — 音乐源与踩坑记录

## 已知限制

- 微信小程序**真机**要求 HTTPS + ICP 备案域名，本地 IP 不行（开发者工具可勾「不校验合法域名」）
- 下载功能在小程序端无文件系统，会降级为「已缓存」只读
