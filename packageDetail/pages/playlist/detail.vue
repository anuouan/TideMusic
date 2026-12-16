<template>
  <view class="page">
    <page-header title="歌单" />

    <empty-state v-if="loading" text="加载中…" />
    <empty-state v-else-if="error" :text="error" action="重试" @action="reload" />

    <template v-else>
      <view class="hero">
        <image class="cover" :src="info.coverImgUrl" mode="aspectFill" />
        <view class="meta">
          <text class="name">{{ info.name }}</text>
          <text class="creator">{{ creatorName }}</text>
          <text class="count">{{ tracks.length }} 首</text>
        </view>
      </view>

      <song-item
        v-for="(t, i) in tracks"
        :key="t.id"
        :song="t"
        :index="i"
        :duration="t.dt"
        :active="player.current.value?.id === t.id"
        @click="onPlay(t, i)"
      />
    </template>
  </view>
</template>

<script setup>
import { computed, ref } from 'vue'
import { onLoad } from '@dcloudio/uni-app'
import { playlistDetail, playlistTracks } from '@/api/playlist'
import { usePlayerStore } from '@/stores/player'
import { useLibraryStore } from '@/stores/library'
import { useAsyncData } from '@/composables/useAsyncData'

const player = usePlayerStore()
const library = useLibraryStore()

const info = ref({})
const tracks = ref([])
const playlistId = ref('')

const creatorName = computed(() => info.value?.creator?.nickname || '')

const { loading, error, load } = useAsyncData(async (id) => {
  const [d, t] = await Promise.all([playlistDetail(id), playlistTracks(id, 500, 0)])
  info.value = d.playlist || {}
  tracks.value = t.songs || []
}, { errorText: '加载失败，请确认音乐源已启动' })

const reload = () => load(playlistId.value)

const onPlay = (song, i) => {
  player.setQueue(tracks.value, i)
  library.addHistory(song)
}

onLoad((q) => {
  if (!q?.id) return
  playlistId.value = q.id
  load(q.id)
})
</script>

<style scoped>
.page {
  min-height: 100vh;
  background: #121212;
  padding: 0 24rpx 40rpx;
}

.hero {
  display: flex;
  margin-bottom: 20rpx;
}

.cover {
  width: 220rpx;
  height: 220rpx;
  border-radius: 16rpx;
  background: #222;
}

.meta {
  flex: 1;
  margin-left: 24rpx;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.name {
  font-size: 32rpx;
  color: #fff;
  font-weight: 600;
  line-height: 1.4;
}

.creator {
  margin-top: 12rpx;
  font-size: 24rpx;
  color: #999;
}

.count {
  margin-top: 8rpx;
  font-size: 22rpx;
  color: #777;
}
</style>
