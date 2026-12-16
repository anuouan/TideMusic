# TideMusic 开发约定

仿汽水音乐的 uni-app 项目（小程序优先）。详细设计见 `docs/`。

## 布局：全局自适应（强制）

**所有页面和组件必须自适应各种屏幕尺寸**，禁止写死像素。

| 场景 | 做法 |
|---|---|
| 尺寸/间距/字号/圆角 | 一律 `rpx`（随屏宽等比缩放） |
| 横向排布 | `flex` + `flex: 1`，禁止固定宽度并排 |
| 图片/封面 | `width: 100%` + 高度用比例或 `min()` 限幅，配 `object-fit: cover` |
| 方块/封面 | 优先 `aspect-ratio: 1`；不稳时用 `padding-bottom: 100%` 或 `min(calc(100vw - ...), 46vh)` |
| 顶部 | `padding-top: var(--status-bar-height)` |
| 底部 | 预留 `env(safe-area-inset-bottom)`，并为固定 tabbar 留出占位高度 |
| 文本溢出 | 单行 ellipsis / 多行 `-webkit-line-clamp` |
| 长屏/短屏 | 竖向用 `flex` 弹性留白（`flex: 1` 占位），不要靠固定 gap 堆叠 |

禁止：
- `px` 写死尺寸（1px 边框除外）
- 固定 `width: 375px` 之类
- 用 `vh` 固定高度而不加限幅（小屏会挤压内容）

## 代码组织

| 层 | 规则 |
|---|---|
| `components/名称/名称.vue` | easycom 自动注册，页面不写 import |
| `api/*.js` | 纯 JS，按业务域拆分，不依赖 Vue |
| `stores/*.js` | 模块级响应式单例，页面用 `useXxxStore()` |
| `utils/` | 无状态工具；跨端差异（`#ifdef`）只放这里 |
| 样式 | 原生 CSS（不依赖 sass 插件），scoped |

## 音乐源

`music-api/`（Node，v4.32.0），端口 3001。客户端 `config.js` → `http://127.0.0.1:3001`，真机靠 `adb reverse tcp:3001 tcp:3001`。
