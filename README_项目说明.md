# 校园课程管理系统

校园课程管理系统用于展示课程、学生、作业、公告等教学管理信息。系统整体风格简洁，适合用于课程信息的日常查看和管理。

## 功能模块

- 登录页：输入账号密码后进入系统
- 数据看板：展示课程数量、学生数量、教师数量、作业提交率等统计信息
- 课程管理：展示课程编号、课程名称、任课教师、学分、上课时间、教室和课程状态
- 学生管理：展示学生学号、姓名、班级、专业、联系方式和学习状态
- 作业统计：展示作业提交情况、完成率图表和作业明细
- 通知公告：展示考试安排、课程提醒、资料归档、系统通知等公告
- 个人中心：展示管理员信息、系统基本信息和功能模块清单

## 技术栈

- HTML
- SCSS / CSS
- JavaScript
- Vite
- ECharts
- 管理后台界面组件

## 登录说明

打开登录页：

```text
production/login.html
```

或通过开发服务器访问：

```text
http://localhost:9173/production/login.html
```

输入账号和密码即可进入系统。

示例：

```text
账号：admin
密码：123456
```

登录后会跳转到：

```text
production/index.html
```

## 本地运行

先安装依赖：

```bash
npm install
```

启动开发服务器：

```bash
npm run dev
```

浏览器打开：

```text
http://localhost:9173/production/login.html
```

## 打包项目

```bash
npm run build
```

打包结果会输出到：

```text
dist/
```

## 主要页面

```text
production/login.html       登录页
production/index.html       数据看板
production/courses.html     课程管理
production/students.html    学生管理
production/homework.html    作业统计
production/notices.html     通知公告
production/profile.html     个人中心
```

## 项目特点

- 中文后台管理界面
- 登录跳转流程完整
- 包含数据卡片、表格、图表和公告卡片
- 页面结构清晰，便于后续扩展
- 支持开发运行和静态打包
