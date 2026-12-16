<template>
  <view class="page">
    <!-- 顶部：模式选择 + 金币 + 搜索 -->
    <view class="header">
      <view class="menu-left" @click="openMode">
        <text class="ico menu-icon">{{ ICON.menu }}</text>
        <text class="menu-text">模式选择</text>
        <text class="menu-arrow">›</text>
      </view>
      <view class="menu-right">
        <view class="coin" @click="toast('金币功能未开放')">
          <text class="ico coin-icon">{{ ICON.coin }}</text>
        </view>
        <text class="ico search-icon" @click="goSearch">{{ ICON.search }}</text>
      </view>
    </view>

    <!-- 封面（等宽自适应，高度受限幅） -->
    <view class="cover-box" @click="togglePlay">
      <image class="cover" :src="song.cover" mode="aspectFill" />
    </view>

    <!-- 歌词 -->
    <view class="lyrics">
      <text class="lyric-line active">{{ song.lyrics[0] }}</text>
      <text class="lyric-line">{{ song.lyrics[1] }}</text>
    </view>

    <!-- 弹性留白：小屏自动压缩，大屏撑开 -->
    <view class="flex-gap"></view>

    <!-- 歌曲信息 -->
    <view class="track">
      <view class="track-title-row">
        <view class="track-title-wrap">
          <view class="track-title-track" :class="{ scrolling: titleScroll }" :style="titleStyle">
            <text class="track-title">{{ song.name }}</text>
            <text v-if="titleScroll" class="track-title clone">{{ song.name }}</text>
          </view>
        </view>
        <view class="tag-row">
          <text v-for="t in song.tags" :key="t" class="tag">{{ t }}</text>
        </view>
      </view>
      <view class="artist-row">
        <view class="artist-wrap">
          <view class="artist-track" :class="{ scrolling: artistScroll }" :style="artistStyle">
            <view class="artist-names">
              <template v-for="(name, i) in song.artists" :key="i">
                <text class="artist">{{ name }}</text>
                <view v-if="i < song.artists.length - 1" class="artist-sep"></view>
              </template>
            </view>
            <view v-if="artistScroll" class="artist-names clone">
              <template v-for="(name, i) in song.artists" :key="'c' + i">
                <text class="artist">{{ name }}</text>
                <view v-if="i < song.artists.length - 1" class="artist-sep"></view>
              </template>
            </view>
          </view>
        </view>
        <view class="follow" @click="toast('已关注')">关注</view>
      </view>
    </view>

    <!-- 操作栏 -->
    <view class="actions">
      <view class="action" @click="toggleLike">
        <view class="act-col">
          <text class="ico act-icon" :class="{ liked }">{{ liked ? ICON.heartFilled : ICON.heart }}</text>
          <text class="act-count">{{ song.likeCount }}</text>
        </view>
      </view>
      <view class="action" @click="toast('评论功能待接入')">
        <view class="act-col">
          <text class="ico act-icon">{{ ICON.comment }}</text>
          <text class="act-count">{{ song.commentCount }}</text>
        </view>
      </view>
      <view class="action" @click="toast('分享功能待接入')">
        <view class="act-col">
          <text class="ico act-icon">{{ ICON.share }}</text>
          <text class="act-count">{{ song.shareCount }}</text>
        </view>
      </view>
      <view class="action more" @click="toast('更多操作待接入')">
        <view class="more-dots">
          <view class="dot"></view>
          <view class="dot"></view>
          <view class="dot"></view>
        </view>
      </view>
    </view>

    <!-- 进度 -->
    <view class="seek-row">
      <slider
        class="seek"
        :value="percent"
        block-size="10"
        activeColor="#ffffff"
        backgroundColor="rgba(255,255,255,0.25)"
        @changing="onChanging"
        @change="onSeek"
      />
      <text class="seek-hint" @click="toast('音质设置待接入')">高音质畅听 ›</text>
    </view>

    <!-- 给固定 tabbar 留位 -->
    <view class="tab-space"></view>

    <tab-bar current="playing" />

    <!-- 听歌模式：左侧抽屉 -->
    <view v-if="modeOpen" class="mode-mask" @click="closeMode"></view>
    <view class="mode-drawer" :class="{ open: modeOpen }">
      <view class="drawer-inner">
        <view class="drawer-header">
          <text class="drawer-title">听歌模式</text>
        </view>

        <view class="mode-vip-row">
          <text class="vip-pill">VIP</text>
          <text class="vip-desc">正在享受精准推荐</text>
          <view class="together">
            <view class="together-plus">+</view>
            <text class="together-text">双人一起听</text>
          </view>
        </view>

        <view class="presets">
          <view
            v-for="(name, i) in PRESETS"
            :key="name"
            class="preset"
            :class="{ active: i === activePreset }"
            @click="choosePreset(name, i)"
          >
            <text v-if="i === activePreset" class="preset-bars">|||</text>
            <text>{{ name }}</text>
          </view>
        </view>

        <scroll-view scroll-y class="mode-scroll" :show-scrollbar="false">
          <view class="mode-grid">
            <view v-for="m in allModes" :key="m.key" class="mode-item" @click="chooseMode(m)">
              <image class="mode-item-icon" :src="'/static/modes/' + m.key + '.png'" mode="aspectFit" />
              <text class="mode-item-name">{{ m.name }}</text>
            </view>
          </view>
        </scroll-view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { computed, ref, watch, onMounted } from 'vue'
import { useMarquee } from '@/composables/useMarquee'
import { PRESETS, allModes } from '@/utils/modes'
import { usePlayerStore } from '@/stores/player'
import { formatDuration } from '@/utils/format'

const player = usePlayerStore()

// 汽水官方 iconfont 码点
const cp = (hex) => String.fromCharCode(hex)
const ICON = {
  coin: cp(0xe8f2),
  search: cp(0xe63d),
  heart: cp(0xe8e3),
  heartFilled: cp(0xe825),
  comment: cp(0xe8bf),
  share: cp(0xe7fb),
  more: cp(0xe631),
  menu: cp(0xe6ee)
}

// 无真实歌曲时的演示数据（与设计稿一致）
const demo = {
  name: '乌云会散开',
  artists: ['江砚歌', '伍十六', '落日色差'],
  badge: '姜可可',
  cover: '/static/demo/cover.jpg',
  tags: ['VIP', '极高', '音效'],
  lyrics: ['破茧后才能起舞', '天空不会一直阴霾 乌云会散开'],
  likeCount: '6w+',
  commentCount: '200',
  shareCount: '2236'
}

const liked = ref(false)
const draggingPercent = ref(null)

const song = computed(() => {
  const cur = player.current.value
  if (!cur) return demo
  return {
    ...demo,
    name: cur.name || demo.name,
    artists:
      (cur.ar || []).map((a) => a.name).filter(Boolean).length > 0
        ? (cur.ar || []).map((a) => a.name).filter(Boolean)
        : demo.artists,
    cover: cur.al?.picUrl || demo.cover
  }
})

// 文本超长滚动：标题最大 2/3，歌手最大 3/4
const {
  scrolling: titleScroll,
  style: titleStyle,
  measure: measureTitle
} = useMarquee('.track-title-wrap', '.track-title-track', { speed: 40 })

const {
  scrolling: artistScroll,
  style: artistStyle,
  measure: measureArtist
} = useMarquee('.artist-wrap', '.artist-track', { speed: 40 })

const measureTexts = () => {
  measureTitle()
  measureArtist()
}

watch(() => song.value.name + '|' + song.value.artists.join('/'), measureTexts)
onMounted(measureTexts)

const percent = computed(() =>
  draggingPercent.value !== null
    ? draggingPercent.value
    : Math.round(player.percent.value)
)

const togglePlay = () => player.toggle()
const toggleLike = () => {
  liked.value = !liked.value
}
const onChanging = (e) => {
  draggingPercent.value = e.detail.value
}
const onSeek = (e) => {
  player.seekPercent(e.detail.value)
  draggingPercent.value = null
}
const toast = (title) => uni.showToast({ title, icon: 'none' })
const goSearch = () => uni.navigateTo({ url: '/packageSearch/pages/search/index' })

// 听歌模式抽屉
const modeOpen = ref(false)
const activePreset = ref(0)

const openMode = () => {
  modeOpen.value = true
}
const closeMode = () => {
  modeOpen.value = false
}
const choosePreset = (name, i) => {
  activePreset.value = i
  closeMode()
  uni.showToast({ title: `已为你开启${name}`, icon: 'none' })
}
const chooseMode = (m) => {
  closeMode()
  uni.showToast({ title: `已选择「${m.name}」`, icon: 'none' })
}
</script>

<style scoped>
.page {
  height: 100vh;
  display: flex;
  flex-direction: column;
  box-sizing: border-box;
  padding: 0 40rpx;
  padding-top: var(--status-bar-height);
  overflow: hidden;
  background: linear-gradient(180deg, #1c2529 0%, #16181a 45%, #121212 100%);
}

/* ---------- 顶部 ---------- */
.header {
  height: 92rpx;
  margin-top: 30rpx;   /* 与状态栏拉开一点距离 */
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-shrink: 0;
}

.menu-left {
  display: flex;
  align-items: center;
  min-width: 0;
}

.menu-icon {
  font-size: 40rpx;
  color: #fff;
  margin-right: 16rpx;
}

.menu-text {
  font-size: 40rpx;
  color: #fff;
  font-weight: 600;
  white-space: nowrap;
}

.menu-arrow {
  font-size: 34rpx;
  color: rgba(255, 255, 255, 0.5);
  margin-left: 8rpx;
}

.menu-right {
  display: flex;
  align-items: center;
  flex-shrink: 0;
}

.coin {
  width: 64rpx;
  height: 64rpx;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.12);
  display: flex;
  align-items: center;
  justify-content: center;
  margin-right: 20rpx;
}

.coin-icon {
  font-size: 40rpx;
  color: #e8c27a;
}

.search-icon {
  font-size: 44rpx;
  color: #ffffff;
}

/* ---------- 封面 ---------- */
.cover-box {
  position: relative;
  width: 100%;
  height: min(calc(100vw - 80rpx), 46vh);
  border-radius: 20rpx;
  overflow: hidden;
  flex-shrink: 1;
  margin-top: 30rpx;   /* 与顶部 header 上方的间距保持一致 */
  background: #1b2225;
}

.cover {
  width: 100%;
  height: 100%;
}

/* ---------- 歌词 ---------- */
.lyrics {
  margin-top: 24rpx;
  padding: 56rpx 0;
  flex-shrink: 0;
}

.lyric-line {
  display: block;
  font-size: 40rpx;
  line-height: 1.55;
  color: rgba(255, 255, 255, 0.45);
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.lyric-line.active {
  color: #ffffff;
  font-weight: 600;
}

.flex-gap {
  flex: 1;
  min-height: 16rpx;
}

/* ---------- 歌曲信息 ---------- */
.track {
  flex-shrink: 0;
}

.track-title-row {
  display: flex;
  align-items: center;
  min-width: 0;
}

/* 标题宽度自适应内容；最大占屏幕 2/3，超出才滚动 */
.track-title-wrap {
  flex: 0 0 auto;
  max-width: 66.67%;
  overflow: hidden;
}

.track-title-track {
  display: inline-flex;
  align-items: center;
  white-space: nowrap;
}

.track-title-track.scrolling {
  animation: marquee var(--dur) linear infinite;
}

@keyframes marquee {
  from { transform: translateX(0); }
  to { transform: translateX(var(--dist)); }
}

.track-title {
  flex-shrink: 0;
  font-size: 46rpx;
  color: #fff;
  font-weight: 700;
  white-space: nowrap;
}

/* 第二份副本，用于无缝衔接 */
.track-title.clone {
  margin-left: 80rpx;
}

.tag-row {
  flex: 0 0 auto;
  display: flex;
  align-items: center;
  margin-left: 16rpx;
  white-space: nowrap;
}

.tag {
  flex-shrink: 0;
  white-space: nowrap;
  font-size: 20rpx;
  color: rgba(255, 255, 255, 0.8);
  background: rgba(255, 255, 255, 0.12);
  border-radius: 6rpx;
  padding: 6rpx 12rpx;
  margin-right: 10rpx;
}

.artist-row {
  display: flex;
  align-items: center;
  margin-top: 16rpx;
  min-width: 0;
}

/* 歌手宽度自适应；最多占屏幕 3/4，超出滚动 */
.artist-wrap {
  flex: 0 0 auto;
  max-width: 75%;
  overflow: hidden;
}

.artist-track {
  display: inline-flex;
  align-items: center;
  white-space: nowrap;
}

.artist-track.scrolling {
  animation: marquee var(--dur) linear infinite;
}

.artist-names {
  display: inline-flex;
  align-items: center;
  white-space: nowrap;
}

.artist-names.clone {
  margin-left: 80rpx;
}

.artist {
  flex-shrink: 0;
  font-size: 32rpx;
  color: rgba(255, 255, 255, 0.6);
  white-space: nowrap;
}

/* 多歌手之间的竖线 */
.artist-sep {
  flex-shrink: 0;
  width: 2rpx;
  height: 24rpx;
  background: rgba(255, 255, 255, 0.35);
  margin: 0 14rpx;
}

.follow {
  margin-left: 16rpx;
  font-size: 22rpx;
  color: rgba(255, 255, 255, 0.8);
  border: 1rpx solid rgba(255, 255, 255, 0.35);
  border-radius: 8rpx;
  padding: 4rpx 16rpx;
  flex-shrink: 0;
}

/* ---------- 操作栏 ---------- */
.actions {
  display: flex;
  align-items: center;
  height: 132rpx;
  flex-shrink: 0;
}

/* 左侧三个图标：固定窄间距排列，不参与整行等分 */
.action {
  position: relative;
  flex: none;
  width: 160rpx;
  display: flex;
  justify-content: flex-start;
}

/* 图标 + 文字为一列：列宽 = 图标宽，文字因此居中在图标正下方 */
.act-col {
  width: 62rpx;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.act-col.small {
  width: 44rpx;
}

.act-icon {
  font-size: 62rpx;
  color: #ffffff;
}

.act-icon.liked {
  /* 点赞态：主题红 */
  color: #e0455a;
}

.act-count {
  margin-top: 6rpx;
  font-size: 20rpx;
  color: rgba(255, 255, 255, 0.75);
  white-space: nowrap;
}

/* 更多：靠右 */
/* 更多：单独靠最右，不参与左侧排列 */
.action.more {
  flex: none;
  width: 64rpx;
  margin-left: auto;
  justify-content: center;
}

/* 更多：三个圆点，间距和粗细可单独调 */
.more-dots {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}

.dot {
  width: 8rpx;
  height: 8rpx;
  border-radius: 50%;
  background: #ffffff;
  margin: 6rpx 0;   /* 上下间隔 */
}



/* ---------- 进度 ---------- */
.seek-row {
  display: flex;
  align-items: center;
  height: 92rpx;
  flex-shrink: 0;
}

.seek {
  flex: 1;
  margin-right: 20rpx;
}

.seek-hint {
  font-size: 22rpx;
  color: rgba(255, 255, 255, 0.6);
  white-space: nowrap;
  flex-shrink: 0;
}

/* ---------- 底部占位 ---------- */
.tab-space {
  height: calc(112rpx + env(safe-area-inset-bottom));
  flex-shrink: 0;
}

/* ---------- 听歌模式抽屉 ---------- */
.mode-mask {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.55);
  z-index: 1000;
}

.mode-drawer {
  position: fixed;
  left: 0;
  top: 0;
  bottom: 0;
  width: 83.33%;
  z-index: 1001;
  transform: translateX(-105%);
  transition: transform 0.28s ease;
  background: linear-gradient(180deg, #3b2028 0%, #2a141b 55%, #1c0f14 100%);
  border-radius: 0 32rpx 32rpx 0;
  overflow: hidden;
}

.mode-drawer.open {
  transform: translateX(0);
}

.drawer-inner {
  height: 100%;
  display: flex;
  flex-direction: column;
  padding: 0 24rpx;
  padding-top: var(--status-bar-height);
}

/* 与播放页 header 相同的上间距 */
.drawer-header {
  height: 92rpx;
  margin-top: 30rpx;
  display: flex;
  align-items: center;
  flex-shrink: 0;
}

.drawer-title {
  font-size: 44rpx;
  color: #fff;
  font-weight: 700;
}

.mode-vip-row {
  display: flex;
  align-items: center;
  margin-top: 6rpx;
  flex-shrink: 0;
}

.vip-pill {
  font-size: 20rpx;
  font-weight: 700;
  color: #23305e;
  background: #dfe6ff;
  border-radius: 8rpx;
  padding: 4rpx 12rpx;
}

.vip-desc {
  margin-left: 12rpx;
  font-size: 22rpx;
  color: rgba(255, 255, 255, 0.65);
}

.together {
  margin-left: auto;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.together-plus {
  width: 52rpx;
  height: 52rpx;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.16);
  color: #fff;
  font-size: 30rpx;
  display: flex;
  align-items: center;
  justify-content: center;
}

.together-text {
  margin-top: 4rpx;
  font-size: 18rpx;
  color: rgba(255, 255, 255, 0.7);
}

.presets {
  margin-top: 24rpx;
  flex-shrink: 0;
}

.preset {
  height: 92rpx;
  border-radius: 20rpx;
  margin-bottom: 18rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 32rpx;
  font-weight: 600;
  color: #ffffff;
  background: rgba(255, 255, 255, 0.08);
}

.preset.active {
  background: #ffffff;
  color: #1a1420;
}

.preset-bars {
  margin-right: 10rpx;
  font-size: 26rpx;
  color: #1a1420;
}

.mode-scroll {
  flex: 1;
  min-height: 0;
  margin-top: 6rpx;
}

.mode-grid {
  display: flex;
  flex-wrap: wrap;
  padding-bottom: 80rpx;
}

.mode-item {
  width: 33.333%;
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 22rpx 0;
}

.mode-item-icon {
  width: 60rpx;
  height: 60rpx;
}

.mode-item-name {
  margin-top: 12rpx;
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.85);
  white-space: nowrap;
}
</style>