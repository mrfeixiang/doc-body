# GitHub Pages 部署指南

## 步骤 1: 创建 GitHub 仓库

1. 访问 [GitHub](https://github.com/new) 创建新仓库
2. 仓库名称: `document-analyzer` (或你喜欢的名称)
3. 选择 Public (公开) 或 Private (私有)
4. **不要**初始化 README、.gitignore 或 LICENSE (我们已经有了)
5. 点击 "Create repository"

## 步骤 2: 连接本地仓库到 GitHub

```bash
# 添加远程仓库 (替换 YOUR_USERNAME 为你的 GitHub 用户名)
git remote add origin https://github.com/YOUR_USERNAME/document-analyzer.git

# 推送代码到 GitHub
git push -u origin main
```

## 步骤 3: 启用 GitHub Pages

1. 进入你的 GitHub 仓库页面
2. 点击 "Settings" (设置) 标签
3. 在左侧菜单中找到 "Pages"
4. 在 "Build and deployment" 部分:
   - **Source**: 选择 "GitHub Actions"
5. 点击 "Save"

## 步骤 4: 验证部署

1. 进入 "Actions" 标签页
2. 应该会看到 "Deploy to GitHub Pages" 工作流正在运行
3. 等待工作流完成 (约 1-2 分钟)
4. 点击工作流查看详情，找到 "Deployment" 链接
5. 你的网站将在以下地址可用:
   ```
   https://YOUR_USERNAME.github.io/document-analyzer/
   ```

## 步骤 5: 更新 README 中的链接 (可选)

更新 README.md 中的 GitHub 链接为你的实际仓库地址。

## 自动部署

之后每次你推送代码到 main 分支时，GitHub Actions 会自动构建并部署到 GitHub Pages。

```bash
# 做一些修改后
git add .
git commit -m "Update documentation"
git push
```

GitHub Actions 会自动触发部署流程。

## 常见问题

**Q: 部署失败怎么办?**
A: 检查 Actions 标签页中的工作流日志，查看错误信息。

**Q: 如何修改网站样式?**
A: 编辑 `index.html` 文件中的 CSS 样式，然后提交推送即可。

**Q: 支持自定义域名吗?**
A: 支持。在仓库 Settings > Pages 中可以配置自定义域名。
