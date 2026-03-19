<template>
  <div class="docs-page">
    <h1 class="page-title">政策法规知识库</h1>
    <div class="container">
      <div class="left-section">
        <h2>政策文件列表</h2>
        <div class="search-box">
          <input
            type="text"
            v-model="searchKeyword"
            placeholder="搜索政策文件..."
            @input="filterDocs"
          >
        </div>
        <div class="doc-list">
          <div
            v-for="doc in filteredDocs"
            :key="doc.id"
            class="doc-item"
            :class="{ active: selectedDoc && selectedDoc.id === doc.id }"
            @click="selectDoc(doc)"
          >
            {{ doc.name }}
          </div>
          <div v-if="filteredDocs.length === 0" class="no-result">
            暂无匹配的政策文件
          </div>
        </div>
      </div>
      <div class="right-section">
        <div v-if="selectedDoc" class="doc-content">
          <h2>{{ selectedDoc.name }}</h2>
          <div class="doc-body">
            {{ selectedDoc.content }}
          </div>
        </div>
        <div v-else class="no-selection">
          请选择左侧的政策文件查看详情
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Docs',
  data() {
    return {
      searchKeyword: '',
      selectedDoc: null,
      docs: [
        { id: 1, name: '中华人民共和国政府采购法（2014修正）', content: '这是《中华人民共和国政府采购法》的内容...' },
        { id: 2, name: '中华人民共和国政府采购法实施条例（国务院令第658号）', content: '这是《实施条例》的内容...' },
        { id: 3, name: '政府采购货物和服务招标投标管理办法（财政部令第87号）', content: '这是87号令的内容...' },
        { id: 4, name: '深圳经济特区政府采购条例', content: '这是《深圳经济特区政府采购条例》的内容...' },
        { id: 5, name: '深圳市2025-2026年政府集中采购目录及限额标准', content: '这是集中采购目录的内容...' },
        { id: 6, name: '政府采购需求管理办法（财库〔2021〕22号）', content: '这是需求管理办法的内容...' },
        { id: 7, name: '政府采购质疑和投诉办法（财政部令第94号）', content: '这是质疑投诉办法的内容...' },
        { id: 8, name: '政府购买服务管理办法（财政部令第102号）', content: '这是购买服务管理办法的内容...' }
      ]
    }
  },
  computed: {
    filteredDocs() {
      if (!this.searchKeyword) {
        return this.docs
      }
      return this.docs.filter(doc =>
        doc.name.toLowerCase().includes(this.searchKeyword.toLowerCase())
      )
    }
  },
  methods: {
    filterDocs() {
      // 搜索功能由计算属性自动处理
    },
    selectDoc(doc) {
      this.selectedDoc = doc
    }
  }
}
</script>

<style scoped>
.docs-page {
  font-family: 'Microsoft YaHei', sans-serif;
}

.page-title {
  text-align: center;
  padding: 20px;
  background-color: #f0f0f0;
  margin: 0;
}

.container {
  display: flex;
  justify-content: space-between;
  width: 100%;
  padding: 20px;
  box-sizing: border-box;
}

.left-section {
  width: 30%;
  min-width: 300px;
  padding: 10px;
  box-sizing: border-box;
  background-color: #e6f7ff;
}

.right-section {
  width: 65%;
  min-width: 400px;
  padding: 10px;
  box-sizing: border-box;
}

.search-box {
  margin-bottom: 15px;
}

.search-box input {
  width: 100%;
  padding: 8px;
  border: 1px solid #ccc;
  border-radius: 4px;
  font-size: 14px;
}

.doc-list {
  max-height: 500px;
  overflow-y: auto;
}

.doc-item {
  padding: 10px;
  border-bottom: 1px solid #ddd;
  cursor: pointer;
  transition: background-color 0.2s;
}

.doc-item:hover {
  background-color: #f0f0f0;
}

.doc-item.active {
  background-color: #1890ff;
  color: white;
}

.no-result, .no-selection {
  padding: 20px;
  text-align: center;
  color: #999;
}

.doc-content {
  height: 100%;
}

.doc-body {
  border: 1px solid #ccc;
  padding: 15px;
  background-color: #f9f9f9;
  max-height: 500px;
  overflow-y: auto;
  white-space: pre-wrap;
}
</style>
