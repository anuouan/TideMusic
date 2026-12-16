<template>
  <view class="page">
    <!-- 顶部搜索 + SVIP -->
    <view class="top-bar">
      <view class="search-pill" @click="goSearch">
        <text class="ico search-icon">{{ ICON.search }}</text>
        <text class="search-text">搜索歌手、歌曲或专辑名</text>
      </view>
      <view class="svip-pill" @click="toast('会员功能未开放')">3元开通 SVIP</view>
    </view>

    <!-- 二级 tab -->
    <view class="tabs">
      <view class="tab active">
        <text>模式探索</text>
        <view class="tab-line"></view>
      </view>
      <view class="tab" @click="toast('活动中心待接入')">
        <text>活动中心</text>
      </view>
    </view>

    <!-- 双列卡片流 -->
    <scroll-view scroll-y class="scroll" :show-scrollbar="false">
      <view class="grid">
        <view v-for="c in cards" :key="c.id" class="card" @click="onCard(c)">
          <image class="cover" :src="'/static/discovery/' + c.cover" mode="aspectFill" />
          <view class="mask"></view>

          <view class="card-body">
            <!-- 歌手卡：头像 + 名字 -->
            <view v-if="c.type === 'artist'" class="artist-line">
              <image class="avatar" :src="'/static/discovery/' + c.avatar" mode="aspectFill" />
              <text class="card-title">{{ c.title }}</text>
            </view>
            <text v-else class="card-title">{{ c.title }}</text>

            <!-- 榜单卡：1/2/3 -->
            <view v-if="c.type === 'rank'" class="rank-list">
              <view v-for="(s, i) in c.list" :key="i" class="rank-row">
                <text class="rank-no">{{ i + 1 }}</text>
                <text class="rank-name">{{ s }}</text>
              </view>
            </view>
            <text v-else class="card-sub">{{ c.sub }}</text>
          </view>
        </view>
      </view>
      <view class="bottom-space"></view>
    </scroll-view>

    <tab-bar current="discovery" />
  </view>
</template>

<script setup>
// 发现页：纯静态布局（后续再接 /personalized 等接口）
const cp = (hex) => String.fromCharCode(hex)
const ICON = { search: cp(0xe63d) }

const cards = [
  { id: 1, type: 'title', cover: 'card1.jpg', title: '抖音爆火动感曲', sub: '摇头晃脑快乐无限' },
  { id: 2, type: 'artist', cover: 'card2.jpg', avatar: 'avatar1.png', title: '橘苡', sub: '根据你的喜好推荐歌手' },
  { id: 3, type: 'artist', cover: 'card3.jpg', avatar: 'avatar2.png', title: '宝石Gem', sub: '说唱新势力，品东北风情' },
  {
    id: 4,
    type: 'rank',
    cover: 'card4.jpg',
    title: '热歌榜',
    list: ['谢谢一辈子', 'OK了 (Vroom)', 'LET GO']
  },
  { id: 5, type: 'title', cover: 'card5.jpg', title: '励志流行', sub: '那些教会我们成长的歌' },
  { id: 6, type: 'title', cover: 'card6.jpg', title: '好运', sub: '爱财爱己，风生水起，进来敲敲电子木鱼' },
  { id: 7, type: 'title', cover: 'card7.jpg', title: '动感电子', sub: '生命不息，节奏不止' },
  { id: 8, type: 'title', cover: 'card8.jpg', title: 'EMO说唱', sub: '孤独症正在流行' },
  { id: 9, type: 'title', cover: 'card9.jpg', title: '孤单时刻', sub: '适合孤单一人安静听的歌' },
  { id: 10, type: 'title', cover: 'card10.jpg', title: '治愈纯音乐', sub: '人群拥挤慢下来生活' }
]

const toast = (title) => uni.showToast({ title, icon: 'none' })
const goSearch = () => uni.navigateTo({ url: '/packageSearch/pages/search/index' })
const onCard = (c) => toast(`「${c.title}」待接入`)
</script>

<style scoped>
.page {
  height: 100vh;
  display: flex;
  flex-direction: column;
  background: #0a0a0a;
  padding-top: var(--status-bar-height);
}

/* ---------- 顶部 ---------- */
.top-bar {
  display: flex;
  align-items: center;
  padding: 12rpx 16rpx 0;
  flex-shrink: 0;
}

.search-pill {
  flex: 1;
  min-width: 0;
  height: 72rpx;
  border-radius: 36rpx;
  background: rgba(255, 255, 255, 0.12);
  display: flex;
  align-items: center;
  padding: 0 24rpx;
}

.search-icon {
  font-size: 30rpx;
  color: rgba(255, 255, 255, 0.85);
  flex-shrink: 0;
}

.search-text {
  margin-left: 14rpx;
  font-size: 26rpx;
  color: rgba(255, 255, 255, 0.55);
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.svip-pill {
  margin-left: 20rpx;
  flex-shrink: 0;
  height: 72rpx;
  padding: 0 24rpx;
  border-radius: 36rpx;
  background: rgba(255, 255, 255, 0.18);
  display: flex;
  align-items: center;
  font-size: 24rpx;
  color: #ffffff;
  font-weight: 600;
}

/* ---------- 二级 tab ---------- */
.tabs {
  display: flex;
  align-items: center;
  padding: 24rpx 32rpx 0;
  flex-shrink: 0;
}

.tab {
  position: relative;
  margin-right: 44rpx;
  font-size: 34rpx;
  color: rgba(255, 255, 255, 0.45);
  padding-bottom: 14rpx;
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
  width: 44rpx;
  height: 6rpx;
  border-radius: 3rpx;
  background: #3ee06a;
}

/* ---------- 卡片流 ---------- */
.scroll {
  flex: 1;
  min-height: 0;
}

.grid {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  padding: 24rpx 16rpx 0;
}

.card {
  position: relative;
  width: calc(50% - 8rpx);
  height: 233rpx;
  border-radius: 24rpx;
  overflow: hidden;
  margin-bottom: 16rpx;
  background: #1b1b1b;
}

.cover {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
}

.mask {
  position: absolute;
  inset: 0;
  background: linear-gradient(to top, rgba(0, 0, 0, 0.92) 0%, rgba(0, 0, 0, 0.45) 45%, rgba(0, 0, 0, 0) 75%);
}

.card-body {
  position: absolute;
  left: 32rpx;
  right: 32rpx;
  bottom: 28rpx;
}

.artist-line {
  display: flex;
  align-items: center;
}

.avatar {
  width: 44rpx;
  height: 44rpx;
  border-radius: 50%;
  margin-right: 14rpx;
  flex-shrink: 0;
}

.card-title {
  font-size: 40rpx;
  color: #ffffff;
  font-weight: 600;
  line-height: 1.3;
  overflow: hidden;
  display: -webkit-box;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 2;
}

.card-sub {
  display: block;
  margin-top: 10rpx;
  font-size: 27rpx;
  color: rgba(255, 255, 255, 0.75);
  line-height: 1.35;
  overflow: hidden;
  display: -webkit-box;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 2;
}

/* 榜单 */
.rank-list {
  margin-top: 8rpx;
}

.rank-row {
  display: flex;
  align-items: center;
  line-height: 1.5;
}

.rank-no {
  width: 32rpx;
  font-size: 26rpx;
  color: rgba(255, 255, 255, 0.8);
  flex-shrink: 0;
}

.rank-name {
  font-size: 26rpx;
  color: rgba(255, 255, 255, 0.9);
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.bottom-space {
  height: calc(120rpx + env(safe-area-inset-bottom));
}
</style>
