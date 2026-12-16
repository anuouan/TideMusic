<template>
  <view class="page">
    <page-header title="广场" :show-back="false" />
    <empty-state icon="🎵" text="音乐广场 · 待实现" />
    <view class="bottom-space"></view>
    <tab-bar current="square" />
  </view>
</template>

<script setup></script>

<style scoped>
.page { min-height: 100vh; background: #121212; padding: 0 24rpx; }
.bottom-space { height: 180rpx; }
</style>
