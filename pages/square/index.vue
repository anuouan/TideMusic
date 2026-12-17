<template>
  <view class="page">
    <!-- 标题 -->
    <view class="header">
      <text class="title">适合「听」的视频</text>
      <text class="ico search-icon" @click="goSearch">{{ ICON.search }}</text>
    </view>

    <!-- 分类 -->
    <scroll-view scroll-x class="cats" :show-scrollbar="false">
      <view class="cat-row">
        <text
          v-for="(c, i) in CATS"
          :key="c"
          class="cat"
          :class="{ active: activeCat === i }"
          @click="activeCat = i"
        >{{ c }}</text>
      </view>
    </scroll-view>

    <!-- 三个快捷入口 -->
    <view class="quick-row">
      <view v-for="q in QUICK" :key="q.name" class="quick" @click="toast(q.name)">
        <text class="ico quick-icon">{{ q.icon }}</text>
        <text class="quick-text">
          {{ q.name }}<text v-if="q.count" class="quick-count">{{ q.count }}</text>
        </text>
      </view>
    </view>

    <!-- 双列视频卡 -->
    <scroll-view scroll-y class="scroll" :show-scrollbar="false">
      <view class="masonry">
        <view v-for="col in 2" :key="col" class="col">
          <view v-for="v in columns[col - 1]" :key="v.id" class="vcard" @click="toast(v.title)">
            <view class="thumb" :style="{ height: v.h + 'rpx' }">
              <image class="thumb-img" :src="'/static/video/' + v.cover" mode="aspectFill" />
              <view class="thumb-like">
                <text class="ico like-icon">{{ ICON.heart }}</text>
                <text class="like-count">{{ v.likes }}</text>
              </view>
              <text class="thumb-dur">{{ v.duration }}</text>
            </view>
            <text class="vtitle">{{ v.title }}</text>
            <text class="vauthor">{{ v.author }}</text>
          </view>
        </view>
      </view>
      <view class="bottom-space"></view>
    </scroll-view>

    <tab-bar current="square" />
  </view>
</template>

<script setup>
import { computed, ref } from 'vue'

const cp = (hex) => String.fromCharCode(hex)
const ICON = {
  search: cp(0xe63d),
  heart: cp(0xe825),
  star: cp(0xe8e6),
  clock: cp(0xe8e9)
}

const CATS = ['关注', '推荐', '小说', '音乐', '现言', '爽文', '助眠', '脱口秀', '男频', '女频', '影视解说']
const activeCat = ref(1)

const QUICK = [
  { name: '我喜欢的', count: '22', icon: ICON.heart },
  { name: '我收藏的', count: '61', icon: ICON.star },
  { name: '历史播放', count: '', icon: ICON.clock }
]

const videos = [
  {
    id: 1, cover: 'v1.jpg', h: 380, likes: '1w+', duration: '55:31',
    title: '缺爱的人更懂得爱人辩论赛完整版 #辩论赛 #...', author: '是阿芒啊'
  },
  {
    id: 2, cover: 'v2.jpg', h: 218, likes: '10w+', duration: '54:23',
    title: '54分23秒#华语辩坛老友赛 不分敌我一穿七 ...', author: '午夜时分'
  },
  {
    id: 3, cover: 'v3.jpg', h: 193, likes: '4w+', duration: '54:23',
    title: '在利益至上的时代，怎么选都有自己的定数 ...', author: '陈晨'
  },
  {
    id: 4, cover: 'v4.jpg', h: 338, likes: '9w+', duration: '11:46',
    title: '“生活没有同花顺，人生的底牌，永远是自己”...', author: '可乐'
  },
  {
    id: 5, cover: 'v3.jpg', h: 193, likes: '2.3w+', duration: '48:10',
    title: '一场让人沉默的辩论，听懂的人都不年轻了', author: '是阿芒啊'
  },
  {
    id: 6, cover: 'v1.jpg', h: 380, likes: '3.6w+', duration: '32:08',
    title: '为什么我们越来越不愿意表达自己？完整版', author: '午夜时分'
  }
]

// 双列瀑布：按奇偶分桶
const columns = computed(() => {
  const left = []
  const right = []
  videos.forEach((v, i) => (i % 2 === 0 ? left : right).push(v))
  return [left, right]
})

const toast = (t) => uni.showToast({ title: t.slice(0, 14), icon: 'none' })
const goSearch = () => uni.navigateTo({ url: '/packageSearch/pages/search/index' })
</script>

<style scoped>
.page {
  height: 100vh;
  display: flex;
  flex-direction: column;
  background: #0a0a0a;
  padding-top: var(--status-bar-height);
}

/* 标题 */
.header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16rpx 24rpx 0;
  flex-shrink: 0;
}

.title {
  font-size: 44rpx;
  font-weight: 700;
  color: #ffffff;
}

.search-icon {
  font-size: 40rpx;
  color: #ffffff;
}

/* 分类 */
.cats {
  flex-shrink: 0;
  margin-top: 18rpx;
  white-space: nowrap;
}

.cat-row {
  display: inline-flex;
  align-items: center;
  padding: 0 24rpx;
}

.cat {
  font-size: 32rpx;
  color: rgba(255, 255, 255, 0.55);
  margin-right: 36rpx;
  flex-shrink: 0;
}

.cat.active {
  color: #ffffff;
  font-weight: 700;
}

/* 快捷入口 */
.quick-row {
  display: flex;
  padding: 22rpx 24rpx 0;
  flex-shrink: 0;
}

.quick {
  flex: 1;
  height: 104rpx;
  border-radius: 16rpx;
  background: rgba(255, 255, 255, 0.08);
  display: flex;
  align-items: center;
  justify-content: center;
}

.quick + .quick {
  margin-left: 16rpx;
}

.quick-icon {
  font-size: 34rpx;
  color: #ffffff;
  margin-right: 10rpx;
}

.quick-text {
  font-size: 26rpx;
  color: rgba(255, 255, 255, 0.9);
}

.quick-count {
  color: rgba(255, 255, 255, 0.55);
}

/* 双列 */
.scroll {
  flex: 1;
  min-height: 0;
}

.masonry {
  display: flex;
  justify-content: space-between;
  padding: 20rpx 16rpx 0;
}

.col {
  width: calc(50% - 8rpx);
}

.vcard {
  margin-bottom: 26rpx;
}

.thumb {
  position: relative;
  width: 100%;
  border-radius: 18rpx;
  overflow: hidden;
  background: #1b1b1b;
}

.thumb-img {
  width: 100%;
  height: 100%;
}

.thumb-like {
  position: absolute;
  left: 16rpx;
  bottom: 14rpx;
  display: flex;
  align-items: center;
}

.like-icon {
  font-size: 26rpx;
  color: #ffffff;
  margin-right: 6rpx;
}

.like-count {
  font-size: 22rpx;
  color: #ffffff;
}

.thumb-dur {
  position: absolute;
  right: 16rpx;
  bottom: 14rpx;
  font-size: 22rpx;
  color: #ffffff;
}

.vtitle {
  display: block;
  margin-top: 14rpx;
  font-size: 28rpx;
  color: #ffffff;
  line-height: 1.4;
  overflow: hidden;
  display: -webkit-box;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 2;
}

.vauthor {
  display: block;
  margin-top: 8rpx;
  font-size: 22rpx;
  color: rgba(255, 255, 255, 0.45);
}

.bottom-space {
  height: calc(140rpx + env(safe-area-inset-bottom));
}
</style>
