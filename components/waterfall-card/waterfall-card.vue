<template>
  <view class="waterfall-card" :style="{ height: height + 'rpx', background: gradient }" @click="$emit('click', item)">
    <image class="cover" :src="item.picUrl" mode="aspectFill" />
    <view class="mask"></view>
    <view class="body">
      <text class="name">{{ item.name }}</text>
      <text v-if="sub" class="sub">{{ sub }}</text>
    </view>
  </view>
</template>

<script setup>
defineProps({
  item: { type: Object, required: true },
  height: { type: Number, default: 300 },
  sub: { type: String, default: '' },
  gradient: { type: String, default: 'linear-gradient(160deg, #2b3a42, #17232a)' }
})
defineEmits(['click'])
</script>

<style scoped>
.waterfall-card {
  position: relative;
  width: 340rpx;
  border-radius: 18rpx;
  overflow: hidden;
  margin-bottom: 20rpx;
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
  background: linear-gradient(to top, rgba(0, 0, 0, 0.75), rgba(0, 0, 0, 0.05));
}

.body {
  position: absolute;
  left: 20rpx;
  right: 20rpx;
  bottom: 20rpx;
}

.name {
  display: block;
  font-size: 28rpx;
  color: #fff;
  font-weight: 600;
  line-height: 1.35;
  overflow: hidden;
  display: -webkit-box;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 2;
}

.sub {
  display: block;
  margin-top: 6rpx;
  font-size: 22rpx;
  color: rgba(255, 255, 255, 0.65);
}
</style>
