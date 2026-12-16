<template>
  <view class="page-header" :style="{ paddingTop: safeTop + 'px' }">
    <text v-if="showBack" class="back" @click="onBack">‹</text>
    <text class="title">{{ title }}</text>
    <slot name="right" />
  </view>
</template>

<script setup>
const props = defineProps({
  title: { type: String, default: '' },
  showBack: { type: Boolean, default: true },
  // 自定义返回时的目标；不传则 navigateBack
  backUrl: { type: String, default: '' }
})

const safeTop = uni.getSystemInfoSync().statusBarHeight || 20

const onBack = () => {
  if (props.backUrl) return uni.reLaunch({ url: props.backUrl })
  const pages = getCurrentPages()
  if (pages.length > 1) uni.navigateBack()
  else uni.reLaunch({ url: '/pages/discovery/index' })
}
</script>

<style scoped>
.page-header {
  display: flex;
  align-items: center;
  padding-bottom: 24rpx;
}

.back {
  width: 60rpx;
  font-size: 56rpx;
  color: #fff;
  line-height: 1;
}

.title {
  flex: 1;
  font-size: 34rpx;
  color: #fff;
  font-weight: 600;
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}
</style>
