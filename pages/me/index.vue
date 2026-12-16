<template>
  <view class="page">
    <page-header title="我的" :show-back="false" />
    <empty-state icon="👤" text="个人中心 · 待实现" />
    <view class="bottom-space"></view>
    <tab-bar current="me" />
  </view>
</template>

<script setup></script>

<style scoped>
.page { min-height: 100vh; background: #121212; padding: 0 24rpx; }
.bottom-space { height: 180rpx; }
</style>
