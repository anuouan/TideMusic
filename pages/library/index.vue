<template>
  <view class="page">
    <page-header title="歌单" :show-back="false" />
    <empty-state icon="☰" text="我的歌单 · 待实现" />
    <view class="bottom-space"></view>
    <tab-bar current="library" />
  </view>
</template>

<script setup></script>

<style scoped>
.page { min-height: 100vh; background: #121212; padding: 0 24rpx; }
.bottom-space { height: 180rpx; }
</style>
