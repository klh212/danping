<template>
  
  <!-- 内容区域 -->
  <div>
    <router-view></router-view>
  </div>
  <!-- 底部导航 -->
  <div class="footer">
    <div class="footer-item" :class="{'active': $route.path === '/browse'}">  
      <router-link to="/browse">
        <svg t="1781913385036" class="icon" viewBox="0 0 1024 1024" version="1.1" xmlns="http://www.w3.org/2000/svg" p-id="1513" width="40" height="40"><path d="M168 512c84-140 204-232 344-232s260 92 344 232c-84 140-204 232-344 232s-260-92-344-232z m60 0c73.6 112.8 170.4 184 284 184s210.4-71.2 284-184c-73.6-112.8-170.4-184-284-184s-210.4 71.2-284 184z" p-id="1514"></path><path d="M512 408a104 104 0 1 1 0 208 104 104 0 0 1 0-208z m0 48a56 56 0 1 0 0 112 56 56 0 0 0 0-112z" p-id="1515"></path></svg>
        <span>浏览</span>
      </router-link>
    </div>
    <div class="footer-item" :class="{'active': $route.path === '/service'}">
      <router-link to="/service">
        <svg t="1781914126032" class="icon" viewBox="0 0 1024 1024" version="1.1" xmlns="http://www.w3.org/2000/svg" p-id="1825" width="40" height="40"><path d="M208 552h48v-88c0-141.2 114.8-256 256-256s256 114.8 256 256v88h48v-88c0-167.6-136.4-304-304-304s-304 136.4-304 304v88z" p-id="1826"></path><path d="M168 496m48 0l40 0q48 0 48 48l0 112q0 48-48 48l-40 0q-48 0-48-48l0-112q0-48 48-48Z" p-id="1827"></path><path d="M720 496m48 0l40 0q48 0 48 48l0 112q0 48-48 48l-40 0q-48 0-48-48l0-112q0-48 48-48Z" p-id="1828"></path><path d="M480.8 793.2l-97.6-97.6 33.6-34 62.8 62.4 134-157.6 36.8 31.2-169.6 195.6z" p-id="1829"></path></svg>
        <span>AI客服</span>
      </router-link>
    </div>
    <div class="footer-item" :class="{'active': $route.path === '/profile'}">
      <router-link to="/profile">
          <svg t="1781914057874" class="icon" viewBox="0 0 1024 1024" version="1.1" xmlns="http://www.w3.org/2000/svg" p-id="1670" width="40" height="40"><path d="M512 192a152 152 0 1 1 0 304 152 152 0 0 1 0-304z m0 48a104 104 0 1 0 0 208 104 104 0 0 0 0-208z" p-id="1671"></path><path d="M200 856c40-175.2 158.8-280 312-280s272 104.8 312 280h-49.6c-37.2-146.8-134.4-232-262.4-232s-225.2 85.2-262.4 232H200z" p-id="1672"></path></svg>
          <span>我的</span>
      </router-link>
    </div>
    
  </div>
</template>
<style scoped>

.footer {
  position: fixed;
  bottom: 0;
  left: 0;
  width: 100%;
  height: 50px;

}
.footer-item {
  position: relative;
  float: left;
  width: 33.33%;
  height: 50px;
}
.footer-item a {
  color: #070707;
  text-decoration: none;
}

svg {
 position: absolute;
 top: -3px;
 left: 50%;
 transform: translateX(-50%);
}
.footer-item span {
  position: absolute;
  top: 35px;
  left: 50%;
  font-size: 12px;
  transform: translate(-50%, -50%);
}
.active span{
  color: #25b354;
}
.active svg{
  fill: #25b354;
}

</style>
