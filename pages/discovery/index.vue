<template>
  <view class="page">
    <page-header title="发现" :show-back="false">
      <template #right>
        <view class="search-pill" @click="goSearch">
          <text class="search-icon">🔍</text>
          <text class="search-text">搜索歌手、歌曲或专辑名</text>
        </view>
      </template>
    </page-header>

    <view class="chips">
      <text class="chip active">推荐歌单</text>
      <text class="chip">排行榜</text>
    </view>

    <empty-state v-if="loading" text="加载中…" />
    <empty-state v-else-if="error" :text="error" action="重试" @action="load" />
    <view v-else class="waterfall">
      <view v-for="col in 2" :key="col" class="col">
        <waterfall-card
          v-for="(item, i) in columns[col - 1]"
          :key="item.id"
          :item="item"
          :height="i % 3 === 1 ? 380 : 300"
          :sub="'播放量 ' + formatCount(item.playCount)"
          :gradient="gradient(i)"
          @click="goPlaylist"
        />
      </view>
    </view>

    <view class="bottom-space"></view>
    <tab-bar current="discovery" />
  </view>
</template>

<script setup>
import { computed, ref } from 'vue'
import { onLoad, onPullDownRefresh } from '@dcloudio/uni-app'
import { personalized } from '@/api/discovery'
import { formatCount } from '@/utils/format'
import { useAsyncData } from '@/composables/useAsyncData'

const { data, loading, error, load } = useAsyncData((limit) => personalized(limit), {
  errorText: '加载失败，请确认音乐源已启动'
})

const playlists = computed(() => data.value?.result || [])

const columns = computed(() => {
  const left = []
  const right = []
  playlists.value.forEach((item, i) => (i % 2 === 0 ? left : right).push(item))
  return [left, right]
})

const gradients = [
  'linear-gradient(160deg, #2b3a42, #17232a)',
  'linear-gradient(160deg, #3a2b42, #231726)',
  'linear-gradient(160deg, #423a2b, #2a2317)',
  'linear-gradient(160deg, #2b3a33, #17231d)',
  'linear-gradient(160deg, #3a2b2b, #241717)'
]
const gradient = (i) => gradients[i % gradients.length]

const goSearch = () => uni.navigateTo({ url: '/packageSearch/pages/search/index' })
const goPlaylist = (item) =>
  uni.navigateTo({ url: `/packageDetail/pages/playlist/detail?id=${item.id}` })

onLoad(() => load(20))
onPullDownRefresh(async () => {
  await load(20)
  uni.stopPullDownRefresh()
})
</script>

<style scoped>
.page {
  min-height: 100vh;
  background: #121212;
  padding: 0 24rpx;
}

.search-pill {
  display: flex;
  align-items: center;
  height: 68rpx;
  padding: 0 24rpx;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 34rpx;
  margin-left: 24rpx;
}

.search-text {
  margin-left: 10rpx;
  font-size: 24rpx;
  color: #999;
}

.chips {
  display: flex;
  margin: 10rpx 0 24rpx;
}

.chip {
  font-size: 30rpx;
  color: #777;
  margin-right: 40rpx;
}

.chip.active {
  color: #fff;
  font-weight: 600;
}

.waterfall {
  display: flex;
  justify-content: space-between;
}

.col {
  width: 340rpx;
}

.bottom-space {
  height: 180rpx;
}
</style>
