<template>
  <div id="app">
    <nav class="nav-bar">
      <router-link to="/" class="nav-link">文件审查</router-link>
      <router-link to="/docs" class="nav-link">政策法规</router-link>
    </nav>
    <router-view />
  </div>
</template>

<script>
export default {
  name: 'App'
}
</script>

<style>
#app {
  font-family: 'Microsoft YaHei', sans-serif;
  width: 100%;
  min-height: 100vh;
}

.nav-bar {
  display: flex;
  background-color: #1890ff;
  padding: 0 20px;
  height: 50px;
  align-items: center;
}

.nav-link {
  color: white;
  text-decoration: none;
  padding: 14px 24px;
  margin-right: 10px;
  font-size: 15px;
  transition: background-color 0.2s;
}

.nav-link:hover {
  background-color: #40a9ff;
}

.nav-link.router-link-active {
  background-color: #096dd9;
}
</style>
