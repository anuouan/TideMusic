<template>
  <view class="page">
    <scroll-view scroll-y class="scroll" :show-scrollbar="false">
      <!-- 顶部：背景 + 听歌时长 + 个人信息 -->
      <view class="hero">
        <image class="hero-bg" src="/static/me/bg.jpg" mode="aspectFill" />
        <view class="hero-mask"></view>

        <view class="hero-top">
          <view class="time-block">
            <text class="time-label">听歌总时长</text>
            <view class="time-value">
              <text class="num">185</text>
              <text class="unit">小时</text>
              <text class="num">34</text>
              <text class="unit">分钟</text>
            </view>
          </view>
          <view class="hero-actions">
            <view class="bell" @click="toast('消息中心待接入')">
              <text class="ico bell-icon">{{ ICON.bell }}</text>
              <text class="bell-badge">3</text>
            </view>
            <text class="ico menu-icon" @click="toast('设置待接入')">{{ ICON.menu }}</text>
          </view>
        </view>

        <view class="activity-pill" @click="toast('活动待接入')">
          你的最爱音乐人新鲜出炉
        </view>

        <view class="profile">
          <image class="avatar" src="/static/me/avatar.png" mode="aspectFill" />
          <view class="profile-info">
            <view class="name-row">
              <text class="nickname">- At parting.</text>
              <text class="vip-tag">VIP</text>
            </view>
            <view class="stats">
              <text class="stat">169 关注</text>
              <text class="stat">17 粉丝</text>
              <text class="stat">0 获赞</text>
            </view>
          </view>
        </view>
      </view>

      <!-- 两个入口 -->
      <view class="big-btns">
        <view class="big-btn" @click="toast('会员功能未开放')">
          <view class="diamond"></view>
          <text class="big-text">会员</text>
        </view>
        <view class="big-btn" @click="toast('AI写歌待接入')">
          <text class="ico big-icon">{{ ICON.ai }}</text>
          <text class="big-text">AI写歌</text>
          <view class="big-dot"></view>
        </view>
      </view>

      <!-- 二级 tab -->
      <view class="tabs">
        <view
          v-for="(t, i) in TABS"
          :key="t"
          class="tab"
          :class="{ active: activeTab === i }"
          @click="activeTab = i"
        >
          <text>{{ t }}</text>
          <view v-if="activeTab === i" class="tab-line"></view>
        </view>
      </view>

      <!-- ========== 歌单 ========== -->
      <view v-if="activeTab === 0">

      <!-- 创建的歌单 -->
      <view class="section-head">
        <text class="section-title">创建的歌单</text>
        <view class="section-actions">
          <view class="section-action" @click="toast('导入待接入')">
            <text class="ico section-icon">{{ ICON.import }}</text>
            <text>导入</text>
          </view>
          <view class="section-action" @click="toast('创建歌单待接入')">
            <text class="plus-icon">+</text>
            <text>创建</text>
          </view>
        </view>
      </view>

      <view class="pl-row" @click="toast('我喜欢待接入')">
        <image class="pl-cover" src="/static/me/liked.jpg" mode="aspectFill" />
        <view class="pl-info">
          <text class="pl-name">我喜欢的音乐</text>
          <text class="pl-count">77 首</text>
        </view>
      </view>

      <view class="pl-row" @click="toast('抖音收藏待接入')">
        <image class="pl-cover" src="/static/me/douyin.jpg" mode="aspectFill" />
        <view class="pl-info">
          <view class="pl-name-row">
            <text class="pl-name">抖音收藏的音乐</text>
            <text class="ico lock-icon">{{ ICON.lock }}</text>
          </view>
          <text class="pl-count">0 首</text>
        </view>
      </view>

      <view class="pl-row" @click="toast('导入外部歌单待接入')">
        <view class="pl-cover import-cover">
          <text class="ico import-icon">{{ ICON.import }}</text>
        </view>
        <view class="pl-info">
          <text class="pl-name">导入外部歌单</text>
        </view>
      </view>

      <!-- 你可能喜欢 -->
      <view class="section-head alone">
        <text class="section-title">你可能喜欢</text>
      </view>

      <view v-for="r in recs" :key="r.id" class="rec-row" @click="toast('「' + r.name + '」待接入')">
        <image class="rec-cover" :src="'/static/me/' + r.cover" mode="aspectFill" />
        <view class="rec-info">
          <text class="rec-name">{{ r.name }}</text>
          <text class="rec-sub">{{ r.sub }}</text>
        </view>
        <view class="rec-play">
          <text class="ico rec-play-icon">{{ ICON.play }}</text>
        </view>
      </view>

      </view>

      <!-- ========== 下载 ========== -->
      <view v-else-if="activeTab === 1">
        <view class="list-head">
          <view class="play-all">
            <view class="play-circle"><text class="ico play-circle-icon">{{ ICON.play }}</text></view>
            <text class="play-all-text">播放全部 0</text>
          </view>
          <text class="ico list-icon">{{ ICON.list }}</text>
        </view>
        <view class="empty">
          <image class="empty-img" src="/static/me/empty-download.png" mode="aspectFit" />
          <text class="empty-title">暂无内容</text>
          <text class="empty-sub">完成下载的歌曲将会在这里显示</text>
        </view>
      </view>

      <!-- ========== 历史播放 ========== -->
      <view v-else-if="activeTab === 2">
        <view class="list-head">
          <view class="play-all">
            <view class="play-circle"><text class="ico play-circle-icon">{{ ICON.play }}</text></view>
            <text class="play-all-text">播放全部</text>
          </view>
          <text class="ico list-icon">{{ ICON.list }}</text>
        </view>
        <view v-for="(song, i) in history" :key="i" class="history-row">
          <text class="history-index" :class="{ playing: i === 0 }">{{ i + 1 }}</text>
          <view class="history-info">
            <view class="history-title-row">
              <text class="history-title" :class="{ playing: i === 0 }">{{ song.name }}</text>
              <text v-if="song.vip" class="vip-mini">VIP</text>
            </view>
            <text class="history-sub">{{ song.artist }} · {{ song.album }}</text>
          </view>
          <text class="ico row-action">{{ ICON.download }}</text>
          <view class="dots">
            <view class="dot"></view>
            <view class="dot"></view>
            <view class="dot"></view>
          </view>
        </view>
      </view>

      <!-- ========== 视频 ========== -->
      <view v-else-if="activeTab === 3">
        <view class="empty">
          <image class="empty-img" src="/static/me/empty-video.png" mode="aspectFit" />
          <text class="empty-title">暂无内容</text>
        </view>
      </view>

      <!-- ========== 音乐分享 ========== -->
      <view v-else>
        <view class="list-head">
          <view class="play-all">
            <view class="play-circle"><text class="ico play-circle-icon">{{ ICON.play }}</text></view>
            <text class="play-all-text">播放全部 1</text>
          </view>
          <text class="ico list-icon">{{ ICON.list }}</text>
        </view>

        <view class="share-item">
          <view class="share-head">
            <image class="share-avatar" src="/static/me/share-avatar.png" mode="aspectFill" />
            <view class="share-user">
              <text class="share-name">- At parting.</text>
              <text class="share-time">2分钟前</text>
            </view>
          </view>
          <text class="share-text">推荐了音乐</text>
          <view class="share-card" @click="toast('歌曲待接入')">
            <image class="share-cover" src="/static/me/share-cover.jpg" mode="aspectFill" />
            <view class="share-card-info">
              <text class="share-song">多少风急交与错</text>
              <text class="share-artist">蛮蛮也西子</text>
            </view>
            <text class="ico share-heart">{{ ICON.heart }}</text>
          </view>
        </view>
      </view>

      <view class="bottom-space"></view>
    </scroll-view>

    <tab-bar current="me" />
  </view>
</template>

<script setup>
import { ref } from 'vue'

const cp = (hex) => String.fromCharCode(hex)
const ICON = {
  bell: cp(0xe906),
  menu: cp(0xe6ee),
  vip: cp(0xe6b8),
  ai: cp(0xe818),
  import: cp(0xe8b1),
  plus: cp(0xe635),
  lock: cp(0xe6c5),
  play: cp(0xe74f),
  list: cp(0xe8ac),
  download: cp(0xe7c7),
  heart: cp(0xe8e3)
}

const TABS = ['歌单', '下载', '历史播放', '视频', '音乐分享']
const activeTab = ref(0)

const history = [
  { name: 'Read All About It(DJ混音版)', artist: '爱睡觉觉', album: 'Read All About It(DJ混音版)' },
  { name: '多少风急交与错', artist: '蛮蛮也西子', album: '多少风急交与错' },
  { name: '学不会遗忘（弹鼓版）', artist: '庄东茹（豆芽鱼）', album: '学不会遗忘', vip: true },
  { name: '爱是自由意志的沉沦辩论赛完整版', artist: '是阿芒啊', album: '爱是自由意志的沉沦' },
  { name: 'Keep Us Guessing', artist: '未知', album: 'Keep Us Guessing' }
]

const recs = [
  { id: 1, cover: 'rec1.jpg', name: '抖音爆火小甜歌', sub: '听了就想谈恋爱' },
  { id: 2, cover: 'rec2.jpg', name: '罗慧君', sub: '根据你的喜好推荐歌手' },
  { id: 3, cover: 'rec3.jpg', name: 'NIKS', sub: '根据你的喜好推荐歌手' },
  { id: 4, cover: 'rec4.jpg', name: '蹦迪电音', sub: '气氛组已就位' },
  { id: 5, cover: 'rec5.jpg', name: '快乐说唱', sub: '一起来疯' }
]

const toast = (title) => uni.showToast({ title, icon: 'none' })
</script>

<style scoped>
.page {
  height: 100vh;
  display: flex;
  flex-direction: column;
  background: #0a0a0a;
}

.scroll {
  flex: 1;
  min-height: 0;
}

/* ---------- 顶部 ---------- */
.hero {
  position: relative;
  height: 540rpx;
  overflow: hidden;
  padding-top: var(--status-bar-height);
}

.hero-bg {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
}

.hero-mask {
  position: absolute;
  inset: 0;
  background: linear-gradient(to bottom, rgba(0, 0, 0, 0.25) 0%, rgba(10, 10, 10, 0.65) 60%, #0a0a0a 100%);
}

.hero-top {
  position: relative;
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  padding: 16rpx 24rpx 0;
}

.time-label {
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.7);
}

.time-value {
  display: flex;
  align-items: baseline;
  margin-top: 6rpx;
}

.num {
  font-size: 64rpx;
  font-weight: 700;
  color: #ffffff;
  line-height: 1;
}

.unit {
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.85);
  margin: 0 6rpx 0 4rpx;
}

.hero-actions {
  display: flex;
  align-items: center;
}

.bell {
  position: relative;
  width: 64rpx;
  height: 64rpx;
  display: flex;
  align-items: center;
  justify-content: center;
}

.bell-icon {
  font-size: 44rpx;
  color: #ffffff;
}

.bell-badge {
  position: absolute;
  top: 0;
  right: 0;
  min-width: 28rpx;
  height: 28rpx;
  padding: 0 6rpx;
  border-radius: 14rpx;
  background: #e0455a;
  color: #fff;
  font-size: 18rpx;
  line-height: 28rpx;
  text-align: center;
}

.menu-icon {
  margin-left: 20rpx;
  font-size: 44rpx;
  color: #ffffff;
}

.activity-pill {
  position: relative;
  display: inline-flex;
  align-items: center;
  margin: 18rpx 0 0 24rpx;
  padding: 10rpx 20rpx;
  border-radius: 10rpx;
  font-size: 22rpx;
  color: #5ee08a;
  background: rgba(46, 160, 84, 0.22);
}

/* 头像行 */
.profile {
  position: relative;
  display: flex;
  align-items: center;
  margin: 48rpx 24rpx 0;
}

.avatar {
  width: 150rpx;
  height: 150rpx;
  border-radius: 50%;
  border: 2rpx solid rgba(255, 255, 255, 0.25);
  flex-shrink: 0;
}

.profile-info {
  flex: 1;
  min-width: 0;
  margin-left: 24rpx;
}

.name-row {
  display: flex;
  align-items: center;
}

.nickname {
  font-size: 36rpx;
  font-weight: 700;
  color: #ffffff;
  max-width: 60%;
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.vip-tag {
  margin-left: 12rpx;
  padding: 2rpx 12rpx;
  border-radius: 6rpx;
  background: #2ecc71;
  color: #08301a;
  font-size: 20rpx;
  font-weight: 700;
}

.stats {
  display: flex;
  margin-top: 14rpx;
}

.stat {
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.75);
  margin-right: 28rpx;
}

/* ---------- 两个入口 ---------- */
.big-btns {
  display: flex;
  padding: 0 24rpx;
  margin-top: 8rpx;
}

.big-btn {
  position: relative;
  flex: 1;
  height: 104rpx;
  border-radius: 20rpx;
  background: rgba(255, 255, 255, 0.07);
  display: flex;
  align-items: center;
  justify-content: center;
}

.big-btn + .big-btn {
  margin-left: 20rpx;
}

.big-icon {
  font-size: 36rpx;
  color: #ffffff;
  margin-right: 12rpx;
}

/* 会员：空心菱形 */
.diamond {
  width: 26rpx;
  height: 26rpx;
  border: 3rpx solid #ffffff;
  border-radius: 4rpx;
  transform: rotate(45deg);
  margin-right: 16rpx;
  flex-shrink: 0;
}

.big-text {
  font-size: 30rpx;
  color: #ffffff;
  font-weight: 600;
}

.big-dot {
  position: absolute;
  top: 18rpx;
  right: 24rpx;
  width: 12rpx;
  height: 12rpx;
  border-radius: 50%;
  background: #2ecc71;
}

/* ---------- tabs ---------- */
.tabs {
  display: flex;
  align-items: center;
  padding: 28rpx 24rpx 0;
}

.tab {
  position: relative;
  margin-right: 40rpx;
  padding-bottom: 14rpx;
  font-size: 32rpx;
  color: rgba(255, 255, 255, 0.45);
  white-space: nowrap;
}

.tab.active {
  color: #ffffff;
  font-weight: 600;
}

.tab-line {
  position: absolute;
  left: 50%;
  bottom: 0;
  transform: translateX(-50%);
  width: 40rpx;
  height: 6rpx;
  border-radius: 3rpx;
  background: #3ee06a;
}

/* ---------- 区块标题 ---------- */
.section-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 30rpx 24rpx 6rpx;
}

.section-head.alone {
  padding-top: 40rpx;
}

.section-title {
  font-size: 26rpx;
  color: rgba(255, 255, 255, 0.55);
}

.section-actions {
  display: flex;
  align-items: center;
}

.section-action {
  display: flex;
  align-items: center;
  margin-left: 32rpx;
  font-size: 26rpx;
  color: rgba(255, 255, 255, 0.85);
}

.section-icon {
  font-size: 28rpx;
  margin-right: 8rpx;
}

.plus-icon {
  font-size: 34rpx;
  line-height: 1;
  margin-right: 8rpx;
}

/* ---------- 歌单行 ---------- */
.pl-row {
  display: flex;
  align-items: center;
  padding: 16rpx 24rpx;
}

.pl-cover {
  width: 114rpx;
  height: 114rpx;
  border-radius: 14rpx;
  background: #1b1b1b;
  flex-shrink: 0;
}

.pl-info {
  flex: 1;
  min-width: 0;
  margin-left: 24rpx;
}

.pl-name-row {
  display: flex;
  align-items: center;
}

.pl-name {
  font-size: 32rpx;
  color: #ffffff;
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.lock-icon {
  margin-left: 10rpx;
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.5);
}

.pl-count {
  display: block;
  margin-top: 8rpx;
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.45);
}

.import-cover {
  display: flex;
  align-items: center;
  justify-content: center;
  background: #2f9db3;
}

.import-icon {
  font-size: 48rpx;
  color: #ffffff;
}

/* ---------- 你可能喜欢 ---------- */
.rec-row {
  display: flex;
  align-items: center;
  padding: 16rpx 24rpx;
}

.rec-cover {
  width: 114rpx;
  height: 114rpx;
  border-radius: 14rpx;
  background: #1b1b1b;
  flex-shrink: 0;
}

.rec-info {
  flex: 1;
  min-width: 0;
  margin-left: 24rpx;
}

.rec-name {
  display: block;
  font-size: 32rpx;
  color: #ffffff;
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.rec-sub {
  display: block;
  margin-top: 8rpx;
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.45);
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.rec-play {
  width: 72rpx;
  height: 72rpx;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.1);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.rec-play-icon {
  font-size: 32rpx;
  color: #ffffff;
}

.bottom-space {
  height: calc(140rpx + env(safe-area-inset-bottom));
}

/* ---------- 子 tab 内容 ---------- */
.list-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 20rpx 24rpx;
}

.play-all {
  display: flex;
  align-items: center;
}

.play-circle {
  width: 64rpx;
  height: 64rpx;
  border-radius: 50%;
  background: #3ee06a;
  display: flex;
  align-items: center;
  justify-content: center;
}

.play-circle-icon {
  font-size: 30rpx;
  color: #0a2a13;
}

.play-all-text {
  margin-left: 16rpx;
  font-size: 30rpx;
  color: #ffffff;
}

.list-icon {
  font-size: 40rpx;
  color: rgba(255, 255, 255, 0.6);
}

/* 空态 */
.empty {
  padding: 120rpx 40rpx;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.empty-img {
  width: 220rpx;
  height: 200rpx;
}

.empty-title {
  margin-top: 36rpx;
  font-size: 32rpx;
  color: rgba(255, 255, 255, 0.55);
}

.empty-sub {
  margin-top: 16rpx;
  font-size: 26rpx;
  color: rgba(255, 255, 255, 0.38);
  text-align: center;
}

/* 历史播放行 */
.history-row {
  display: flex;
  align-items: center;
  padding: 20rpx 24rpx;
}

.history-index {
  width: 48rpx;
  font-size: 28rpx;
  color: rgba(255, 255, 255, 0.35);
  flex-shrink: 0;
}

.history-index.playing {
  color: #3ee06a;
}

.history-info {
  flex: 1;
  min-width: 0;
}

.history-title-row {
  display: flex;
  align-items: center;
}

.history-title {
  font-size: 30rpx;
  color: #ffffff;
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
  max-width: 70%;
}

.history-title.playing {
  color: #3ee06a;
}

.vip-mini {
  margin-left: 10rpx;
  padding: 2rpx 8rpx;
  border-radius: 4rpx;
  background: #2ecc71;
  color: #08301a;
  font-size: 18rpx;
  font-weight: 700;
  flex-shrink: 0;
}

.history-sub {
  display: block;
  margin-top: 8rpx;
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.4);
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.row-action {
  font-size: 38rpx;
  color: rgba(255, 255, 255, 0.6);
  margin-left: 16rpx;
  flex-shrink: 0;
}

.dots {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-left: 20rpx;
  flex-shrink: 0;
}

.dots .dot {
  width: 8rpx;
  height: 8rpx;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.6);
  margin: 4rpx 0;
}

/* 音乐分享 */
.share-item {
  padding: 12rpx 24rpx 0;
}

.share-head {
  display: flex;
  align-items: center;
}

.share-avatar {
  width: 80rpx;
  height: 80rpx;
  border-radius: 50%;
  flex-shrink: 0;
}

.share-user {
  margin-left: 16rpx;
}

.share-name {
  display: block;
  font-size: 30rpx;
  color: #ffffff;
}

.share-time {
  display: block;
  margin-top: 4rpx;
  font-size: 22rpx;
  color: rgba(255, 255, 255, 0.4);
}

.share-text {
  display: block;
  margin-top: 16rpx;
  font-size: 28rpx;
  color: rgba(255, 255, 255, 0.85);
}

.share-card {
  display: flex;
  align-items: center;
  margin-top: 20rpx;
  padding: 16rpx;
  border-radius: 20rpx;
  background: rgba(255, 255, 255, 0.07);
}

.share-cover {
  width: 120rpx;
  height: 120rpx;
  border-radius: 12rpx;
  flex-shrink: 0;
}

.share-card-info {
  flex: 1;
  min-width: 0;
  margin-left: 20rpx;
}

.share-song {
  display: block;
  font-size: 32rpx;
  color: #ffffff;
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.share-artist {
  display: block;
  margin-top: 8rpx;
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.45);
}

.share-heart {
  font-size: 40rpx;
  color: rgba(255, 255, 255, 0.7);
  margin-left: 16rpx;
}
</style>
