<template>
  <div class="home">
    <div class="title">采购需求文件审查工具</div>
    <div class="container">
      <!-- 左侧：文件上传区域 -->
      <div class="left-section">
        <div class="section-title">文件上传</div>
        <div class="file-upload">
          <input type="file" id="fileInput" style="display: none;" multiple @change="handleFileSelect">
          <button class="btn-primary" @click="triggerFileSelect">
            <span class="btn-icon">📁</span> 选择文件
          </button>
          <div
            class="drop-area"
            :class="{ 'drag-over': isDragOver }"
            @click="triggerFileSelect"
            @dragover.prevent="isDragOver = true"
            @dragleave.prevent="isDragOver = false"
            @drop.prevent="handleDrop"
          >
            <div class="drop-icon">📄</div>
            <div>将文件拖拽到此处</div>
            <div class="drop-hint">支持 PDF、DOC、DOCX 格式</div>
          </div>

          <!-- 已选文件列表 -->
          <div v-if="selectedFiles.length > 0" class="file-list">
            <div class="file-list-header">已选择文件 ({{ selectedFiles.length }})：</div>
            <div
              v-for="(file, index) in selectedFiles"
              :key="index"
              class="file-item"
              :class="{ 'file-error': file.error }"
            >
              <span class="file-icon">{{ file.error ? '❌' : '📄' }}</span>
              <span class="file-name">{{ file.name }}</span>
              <span class="file-size">{{ formatFileSize(file.size) }}</span>
              <span v-if="file.error" class="file-error-msg">{{ file.error }}</span>
              <button class="btn-remove" @click="removeFile(index)">×</button>
            </div>
          </div>

          <div class="button-group">
            <button class="btn-primary" @click="startAudit" :disabled="!canStartAudit">
              开始审查
            </button>
            <button class="btn-secondary" @click="clearAll">清空</button>
          </div>
        </div>

        <!-- 审查进度 -->
        <div class="progress-section">
          <div class="section-title">审查进度</div>
          <div class="progress-steps">
            <div
              v-for="(step, index) in auditSteps"
              :key="index"
              class="progress-step"
              :class="{ 'active': step.active, 'completed': step.completed }"
            >
              <div class="step-indicator">
                <span v-if="step.completed">✓</span>
                <span v-else>{{ index + 1 }}</span>
              </div>
              <div class="step-content">
                <div class="step-title">{{ step.title }}</div>
                <div class="step-desc">{{ step.description }}</div>
              </div>
            </div>
          </div>
          <div v-if="isAuditing" class="progress-bar-container">
            <div class="progress-bar" :style="{ width: progressPercent + '%' }"></div>
          </div>
          <div class="progress-text">{{ progressText }}</div>
        </div>
      </div>

      <!-- 右侧：审查结果区域 -->
      <div class="right-section">
        <div class="section-title">审查结果</div>
        <div v-if="!hasResult" class="result-placeholder">
          <div class="placeholder-icon">📋</div>
          <div>请先上传文件并开始审查</div>
        </div>
        <div v-else class="result-content">
          <!-- 结果摘要 -->
          <div class="result-summary">
            <div class="summary-item">
              <div class="summary-value">{{ auditResult.totalIssues }}</div>
              <div class="summary-label">发现问题</div>
            </div>
            <div class="summary-item">
              <div class="summary-value" style="color: #ff4d4f;">{{ auditResult.critical }}</div>
              <div class="summary-label">严重问题</div>
            </div>
            <div class="summary-item">
              <div class="summary-value" style="color: #faad14;">{{ auditResult.warning }}</div>
              <div class="summary-label">警告</div>
            </div>
            <div class="summary-item">
              <div class="summary-value" style="color: #52c41a;">{{ auditResult.pass }}</div>
              <div class="summary-label">通过</div>
            </div>
          </div>

          <!-- 详细问题列表 -->
          <div class="issue-list">
            <div
              v-for="(issue, index) in auditResult.issues"
              :key="index"
              class="issue-item"
              :class="'issue-' + issue.level"
            >
              <div class="issue-header">
                <span class="issue-level">{{ issue.levelText }}</span>
                <span class="issue-category">{{ issue.category }}</span>
              </div>
              <div class="issue-title">{{ issue.title }}</div>
              <div class="issue-description">{{ issue.description }}</div>
              <div v-if="issue.reference" class="issue-reference">
                依据：{{ issue.reference }}
              </div>
              <div v-if="issue.suggestion" class="issue-suggestion">
                建议：{{ issue.suggestion }}
              </div>
            </div>
          </div>

          <!-- 操作按钮 -->
          <div class="result-actions">
            <button class="btn-primary" @click="downloadReport">下载审查报告</button>
            <button class="btn-secondary" @click="exportIssues">导出问题清单</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Home',
  data() {
    return {
      selectedFiles: [],
      isDragOver: false,
      isAuditing: false,
      currentStep: -1,
      hasResult: false,

      // 审查步骤
      auditSteps: [
        { title: '文件解析', description: '正在解析上传的文件...', active: false, completed: false },
        { title: '内容提取', description: '提取文件中的关键信息...', active: false, completed: false },
        { title: '合规检查', description: '对照政策法规进行合规性检查...', active: false, completed: false },
        { title: '问题分析', description: '分析并生成问题报告...', active: false, completed: false },
        { title: '报告生成', description: '生成最终审查报告...', active: false, completed: false }
      ],

      // 模拟审查结果
      auditResult: {
        totalIssues: 0,
        critical: 0,
        warning: 0,
        pass: 0,
        issues: []
      }
    }
  },
  computed: {
    canStartAudit() {
      return this.selectedFiles.length > 0 && !this.isAuditing && !this.selectedFiles.some(f => f.error)
    },
    progressPercent() {
      if (!this.isAuditing) return 0
      return ((this.currentStep + 1) / this.auditSteps.length) * 100
    },
    progressText() {
      if (this.isAuditing) {
        return `正在执行: ${this.auditSteps[this.currentStep]?.description || ''}`
      }
      if (this.hasResult) {
        return '审查完成'
      }
      return '等待开始审查'
    }
  },
  methods: {
    triggerFileSelect() {
      document.getElementById('fileInput').click()
    },

    handleFileSelect(event) {
      this.addFiles(event.target.files)
    },

    handleDrop(event) {
      this.isDragOver = false
      this.addFiles(event.dataTransfer.files)
    },

    addFiles(files) {
      for (const file of files) {
        const fileObj = {
          name: file.name,
          size: file.size,
          type: file.type,
          rawFile: file,
          error: null
        }

        // 验证文件
        const validation = this.validateFile(file)
        if (!validation.valid) {
          fileObj.error = validation.message
        }

        // 检查是否已存在
        const exists = this.selectedFiles.some(f => f.name === file.name)
        if (!exists) {
          this.selectedFiles.push(fileObj)
        }
      }
      this.hasResult = false
    },

    validateFile(file) {
      // 检查文件大小 (最大 10MB)
      if (file.size > 10 * 1024 * 1024) {
        return { valid: false, message: '文件大小超过10MB限制' }
      }

      // 检查文件类型
      const allowedTypes = [
        'application/pdf',
        'application/msword',
        'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
      ]
      const allowedExtensions = ['.pdf', '.doc', '.docx']
      const ext = file.name.toLowerCase().slice(file.name.lastIndexOf('.'))

      if (!allowedTypes.includes(file.type) && !allowedExtensions.includes(ext)) {
        return { valid: false, message: '不支持的文件格式' }
      }

      return { valid: true }
    },

    removeFile(index) {
      this.selectedFiles.splice(index, 1)
      document.getElementById('fileInput').value = ''
    },

    clearAll() {
      this.selectedFiles = []
      this.hasResult = false
      this.currentStep = -1
      this.auditSteps.forEach(step => {
        step.active = false
        step.completed = false
      })
      document.getElementById('fileInput').value = ''
    },

    formatFileSize(bytes) {
      if (bytes < 1024) return bytes + ' B'
      if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + ' KB'
      return (bytes / (1024 * 1024)).toFixed(1) + ' MB'
    },

    async startAudit() {
      if (!this.canStartAudit) return

      this.isAuditing = true
      this.hasResult = false
      this.currentStep = -1

      // 模拟审查过程
      for (let i = 0; i < this.auditSteps.length; i++) {
        this.currentStep = i
        this.auditSteps[i].active = true

        await new Promise(resolve => setTimeout(resolve, 800 + Math.random() * 500))

        this.auditSteps[i].active = false
        this.auditSteps[i].completed = true
      }

      // 生成模拟审查结果
      this.generateAuditResult()

      this.isAuditing = false
      this.currentStep = -1
    },

    generateAuditResult() {
      // 模拟审查结果数据
      this.auditResult = {
        totalIssues: 5,
        critical: 2,
        warning: 2,
        pass: 1,
        issues: [
          {
            level: 'critical',
            levelText: '严重问题',
            category: '采购方式',
            title: '未按规定选择采购方式',
            description: '该采购项目预算金额达到公开招标限额标准，但采购文件中采用了竞争性磋商方式',
            reference: '《政府采购法》第二十七条、《政府采购货物和服务招标投标管理办法》第七条',
            suggestion: '建议将采购方式变更为公开招标'
          },
          {
            level: 'critical',
            levelText: '严重问题',
            category: '评分标准',
            title: '评分标准设置不合理',
            description: '价格分占比为60%，超过了货物类项目价格分上限要求',
            reference: '《政府采购货物和服务招标投标管理办法》第五十五条',
            suggestion: '建议将价格分调整为30-40%'
          },
          {
            level: 'warning',
            levelText: '警告',
            category: '资质要求',
            title: '供应商资质条件过高',
            description: '要求供应商具有特定地区的资质证书，变相限制了外地供应商参与',
            reference: '《政府采购法》第五条',
            suggestion: '建议取消地区限制性资质要求'
          },
          {
            level: 'warning',
            levelText: '警告',
            category: '合同条款',
            title: '合同条款不完整',
            description: '采购合同未明确约定履约验收标准和违约责任',
            reference: '《政府采购法实施条例》第四十五条',
            suggestion: '建议补充履约验收标准和违约责任条款'
          },
          {
            level: 'pass',
            levelText: '通过',
            category: '信息披露',
            title: '采购信息公告完整',
            description: '采购公告包含了所有必要信息，符合信息披露要求',
            reference: '',
            suggestion: ''
          }
        ]
      }
      this.hasResult = true
    },

    downloadReport() {
      console.log('下载审查报告')
      alert('审查报告下载功能开发中...')
    },

    exportIssues() {
      console.log('导出问题清单')
      alert('问题清单导出功能开发中...')
    }
  }
}
</script>

<style scoped>
.home {
  font-family: 'Microsoft YaHei', sans-serif;
  min-height: calc(100vh - 50px);
  background-color: #f5f5f5;
}

.title {
  text-align: center;
  font-size: 24px;
  font-weight: bold;
  padding: 20px;
  background-color: #fff;
  border-bottom: 1px solid #e8e8e8;
}

.container {
  display: flex;
  padding: 20px 5%;
  gap: 20px;
  min-height: calc(100vh - 80px);
}

.left-section, .right-section {
  background-color: #fff;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.left-section {
  width: 35%;
  display: flex;
  flex-direction: column;
}

.right-section {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.section-title {
  font-size: 18px;
  font-weight: bold;
  margin-bottom: 15px;
  padding-bottom: 10px;
  border-bottom: 2px solid #1890ff;
}

/* 文件上传样式 */
.file-upload {
  margin-bottom: 20px;
}

.btn-primary {
  background-color: #1890ff;
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 14px;
  transition: background-color 0.2s;
}

.btn-primary:hover:not(:disabled) {
  background-color: #40a9ff;
}

.btn-primary:disabled {
  background-color: #d9d9d9;
  cursor: not-allowed;
}

.btn-secondary {
  background-color: #fff;
  color: #666;
  border: 1px solid #d9d9d9;
  padding: 10px 20px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 14px;
  margin-left: 10px;
}

.btn-secondary:hover {
  color: #1890ff;
  border-color: #1890ff;
}

.btn-icon {
  margin-right: 5px;
}

.drop-area {
  border: 2px dashed #d9d9d9;
  border-radius: 8px;
  padding: 30px;
  margin-top: 15px;
  text-align: center;
  cursor: pointer;
  transition: all 0.2s;
}

.drop-area:hover, .drop-area.drag-over {
  border-color: #1890ff;
  background-color: #e6f7ff;
}

.drop-icon {
  font-size: 40px;
  margin-bottom: 10px;
}

.drop-hint {
  font-size: 12px;
  color: #999;
  margin-top: 5px;
}

.file-list {
  margin-top: 15px;
}

.file-list-header {
  font-size: 14px;
  font-weight: bold;
  margin-bottom: 10px;
}

.file-item {
  display: flex;
  align-items: center;
  padding: 8px 10px;
  background-color: #fafafa;
  border-radius: 4px;
  margin-bottom: 5px;
  font-size: 13px;
}

.file-icon {
  margin-right: 8px;
}

.file-name {
  flex: 1;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.file-size {
  color: #999;
  margin: 0 10px;
}

.file-error-msg {
  color: #ff4d4f;
  font-size: 12px;
  margin-right: 10px;
}

.file-item.file-error {
  background-color: #fff2f0;
  border: 1px solid #ffccc7;
}

.btn-remove {
  background: none;
  border: none;
  color: #999;
  font-size: 18px;
  cursor: pointer;
  padding: 0 5px;
}

.btn-remove:hover {
  color: #ff4d4f;
}

.button-group {
  margin-top: 15px;
}

/* 审查进度样式 */
.progress-section {
  flex: 1;
}

.progress-steps {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.progress-step {
  display: flex;
  align-items: flex-start;
  padding: 10px;
  background-color: #fafafa;
  border-radius: 4px;
  opacity: 0.6;
  transition: all 0.3s;
}

.progress-step.active {
  opacity: 1;
  background-color: #e6f7ff;
  border-left: 3px solid #1890ff;
}

.progress-step.completed {
  opacity: 1;
  background-color: #f6ffed;
  border-left: 3px solid #52c41a;
}

.step-indicator {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background-color: #d9d9d9;
  color: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
  margin-right: 10px;
  flex-shrink: 0;
}

.progress-step.completed .step-indicator {
  background-color: #52c41a;
}

.progress-step.active .step-indicator {
  background-color: #1890ff;
}

.step-title {
  font-weight: bold;
  font-size: 14px;
}

.step-desc {
  font-size: 12px;
  color: #666;
  margin-top: 2px;
}

.progress-bar-container {
  height: 6px;
  background-color: #f0f0f0;
  border-radius: 3px;
  margin-top: 15px;
  overflow: hidden;
}

.progress-bar {
  height: 100%;
  background-color: #1890ff;
  transition: width 0.3s;
}

.progress-text {
  text-align: center;
  margin-top: 10px;
  font-size: 13px;
  color: #666;
}

/* 结果区域样式 */
.result-placeholder {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: #999;
}

.placeholder-icon {
  font-size: 60px;
  margin-bottom: 15px;
}

.result-content {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.result-summary {
  display: flex;
  justify-content: space-around;
  padding: 20px;
  background-color: #fafafa;
  border-radius: 8px;
  margin-bottom: 20px;
}

.summary-item {
  text-align: center;
}

.summary-value {
  font-size: 32px;
  font-weight: bold;
  color: #1890ff;
}

.summary-label {
  font-size: 14px;
  color: #666;
  margin-top: 5px;
}

.issue-list {
  flex: 1;
  overflow-y: auto;
  max-height: 400px;
}

.issue-item {
  border-radius: 8px;
  padding: 15px;
  margin-bottom: 10px;
  border-left: 4px solid;
}

.issue-critical {
  background-color: #fff2f0;
  border-left-color: #ff4d4f;
}

.issue-warning {
  background-color: #fffbe6;
  border-left-color: #faad14;
}

.issue-pass {
  background-color: #f6ffed;
  border-left-color: #52c41a;
}

.issue-header {
  display: flex;
  gap: 10px;
  margin-bottom: 8px;
}

.issue-level {
  font-size: 12px;
  padding: 2px 8px;
  border-radius: 4px;
  font-weight: bold;
}

.issue-critical .issue-level {
  background-color: #ffccc7;
  color: #ff4d4f;
}

.issue-warning .issue-level {
  background-color: #ffe58f;
  color: #d48806;
}

.issue-pass .issue-level {
  background-color: #b7eb8f;
  color: #52c41a;
}

.issue-category {
  font-size: 12px;
  color: #999;
}

.issue-title {
  font-weight: bold;
  font-size: 15px;
  margin-bottom: 5px;
}

.issue-description {
  font-size: 13px;
  color: #666;
  line-height: 1.6;
}

.issue-reference, .issue-suggestion {
  font-size: 12px;
  margin-top: 8px;
  padding: 8px;
  background-color: rgba(255, 255, 255, 0.5);
  border-radius: 4px;
}

.result-actions {
  margin-top: 20px;
  display: flex;
  gap: 10px;
  justify-content: center;
}
</style>
