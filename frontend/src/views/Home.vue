<template>
  <div class="home">
    <el-container>
      <el-header>
        <div class="header-content">
          <h1>产业互联综合服务平台</h1>
          <div class="header-right">
            <el-button v-if="!isLoggedIn" @click="$router.push('/login')">登录</el-button>
            <el-button v-else type="primary" @click="handleLogout">退出</el-button>
          </div>
        </div>
      </el-header>
      <el-main>
        <!-- 首页内容 -->
      </el-main>
    </el-container>
  </div>
</template>

<script>
export default {
  name: 'Home',
  data() {
    return {
      isLoggedIn: false
    };
  },
  mounted() {
    this.checkLoginStatus();
  },
  methods: {
    checkLoginStatus() {
      this.isLoggedIn = !!localStorage.getItem('token');
    },
    handleLogout() {
      localStorage.removeItem('token');
      localStorage.removeItem('user');
      this.isLoggedIn = false;
      this.$router.push('/login');
    }
  }
};
</script>

<style scoped>
.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 20px;
}

.header-right {
  display: flex;
  gap: 10px;
}
</style>