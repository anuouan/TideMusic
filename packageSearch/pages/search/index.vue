<template>
  <view class="page">
    <view class="header">
      <text class="back" @click="back">‹</text>
      <view class="search-box">
        <input
          v-model="keyword"
          class="input"
          placeholder="搜索歌手、歌曲或专辑名"
          placeholder-class="ph"
          confirm-type="search"
          @confirm="doSearch"
        />
      </view>
      <text class="do" @click="doSearch">搜索</text>
    </view>

    <view v-if="!searched" class="hot">
      <text class="hot-title">热搜榜</text>
      <view v-for="(h, i) in hots" :key="h.searchWord" class="hot-row" @click="quickSearch(h.searchWord)">
        <text class="rank">{{ i + 1 }}</text>
        <text class="word">{{ h.searchWord }}</text>
      </view>
      <empty-state v-if="!hots.length" text="热搜加载失败" />
    </view>

    <empty-state v-else-if="loading" text="搜索中…" />
    <empty-state v-else-if="!results.length" text="没有找到相关歌曲" />

    <view v-else>
      <song-item
        v-for="(s, i) in results"
        :key="s.id"
        :song="s"
        :index="i"
        :duration="s.dt"
        @click="onPlay(s, i)"
      />
    </view>
  </view>
</template>

<script setup>
import { ref } from 'vue'
import { search, hotSearch } from '@/api/search'
import { usePlayerStore } from '@/stores/player'
import { useLibraryStore } from '@/stores/library'

const player = usePlayerStore()
const library = useLibraryStore()

const keyword = ref('')
const results = ref([])
const hots = ref([])
const loading = ref(false)
const searched = ref(false)

const back = () => uni.navigateBack()

const loadHot = async () => {
  try {
    const res = await hotSearch()
    hots.value = (res.data || []).slice(0, 10)
  } catch (e) {
    console.error(e)
  }
}

const doSearch = async () => {
  const kw = keyword.value.trim()
  if (!kw) return
  loading.value = true
  searched.value = true
  try {
    const res = await search(kw, 1, 30, 0)
    results.value = res?.result?.songs || []
  } catch (e) {
    results.value = []
  } finally {
    loading.value = false
  }
}

const quickSearch = (word) => {
  keyword.value = word
  doSearch()
}

const onPlay = (song, i) => {
  player.setQueue(results.value, i)
  library.addHistory(song)
}

loadHot()
</script>

<style scoped>
.page {
  min-height: 100vh;
  background: #121212;
  padding: 0 24rpx 40rpx;
}

.header {
  display: flex;
  align-items: center;
  padding: 88rpx 0 24rpx;
}

.back {
  font-size: 56rpx;
  color: #fff;
  width: 60rpx;
}

.search-box {
  flex: 1;
  height: 68rpx;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 34rpx;
  display: flex;
  align-items: center;
  padding: 0 24rpx;
}

.input {
  flex: 1;
  font-size: 26rpx;
  color: #fff;
}

.ph {
  color: #888;
}

.do {
  margin-left: 20rpx;
  font-size: 28rpx;
  color: #fff;
}

.hot {
  margin-top: 20rpx;
}

.hot-title {
  font-size: 30rpx;
  color: #fff;
  font-weight: 600;
}

.hot-row {
  display: flex;
  align-items: center;
  padding: 22rpx 0;
  border-bottom: 1rpx solid rgba(255, 255, 255, 0.05);
}

.rank {
  width: 56rpx;
  font-size: 26rpx;
  color: #e0455a;
  font-weight: 600;
}

.word {
  font-size: 28rpx;
  color: #eee;
}
</style>
