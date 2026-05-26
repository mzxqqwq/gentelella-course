# -*- coding: utf-8 -*-
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRODUCTION = ROOT / "production"


def page(title, page_key, breadcrumb, body):
    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | 校园课程管理系统</title>
<link rel="icon" href="../images/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<script type="module" src="/src/main-v4.js"></script>
</head>
<body data-shell="admin" data-page="{page_key}" data-breadcrumb="{breadcrumb}">

<main class="main">
<div class="page-wrapper">
{body}
</div>
</main>

</body>
</html>
'''

index_body = '''
  <div class="page-header">
    <div class="page-header-row">
      <div><div class="page-pretitle">Overview</div><h1 class="page-title">校园课程数据看板</h1></div>
      <div class="page-actions"><a class="btn btn-outline" href="courses.html">查看课程</a><a class="btn btn-primary" href="homework.html">作业统计</a></div>
    </div>
  </div>

  <div class="row col-4">
    <div class="card"><div class="stat"><div class="stat-icon teal"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M4 19.5A2.5 2.5 0 016.5 17H20"/><path d="M4 4.5A2.5 2.5 0 016.5 2H20v20H6.5A2.5 2.5 0 014 19.5z"/></svg></div><div class="stat-content"><div class="stat-label">课程总数</div><div class="stat-value-row"><span class="stat-value">36</span><span class="stat-change up">+4</span></div><div class="stat-subtext">本学期新增 4 门课程</div></div></div></div>
    <div class="card"><div class="stat"><div class="stat-icon blue"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="7" r="4"/><path d="M5 21a7 7 0 0114 0"/></svg></div><div class="stat-content"><div class="stat-label">学生人数</div><div class="stat-value-row"><span class="stat-value">1,248</span><span class="stat-change up">8%</span></div><div class="stat-subtext">覆盖 18 个教学班</div></div></div></div>
    <div class="card"><div class="stat"><div class="stat-icon yellow"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M12 14l9-5-9-5-9 5 9 5z"/><path d="M12 14l6.16-3.42A12 12 0 0119 15c0 3-3 5-7 5s-7-2-7-5a12 12 0 01.84-4.42L12 14z"/></svg></div><div class="stat-content"><div class="stat-label">任课教师</div><div class="stat-value-row"><span class="stat-value">64</span><span class="stat-change up">+6</span></div><div class="stat-subtext">含公共课与专业课教师</div></div></div></div>
    <div class="card"><div class="stat"><div class="stat-icon green"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 12l6 6L21 6"/></svg></div><div class="stat-content"><div class="stat-label">作业提交率</div><div class="stat-value-row"><span class="stat-value">92%</span><span class="stat-change up">5%</span></div><div class="stat-subtext">较上周提升 5%</div></div></div></div>
  </div>

  <div class="row col-8-4">
    <div class="card">
      <div class="chart-header"><div class="chart-header-left"><div class="card-title">课程访问趋势</div><div class="chart-stat" style="margin-top:8px">6,782 <span style="font-size:13px;font-weight:500;color:var(--green)">↑ 7%</span></div><div style="font-size:11.5px;color:var(--text-muted)">最近 7 天课程平台访问情况</div></div><div class="chart-tabs"><button class="chart-tab active">7 天</button><button class="chart-tab">30 天</button><button class="chart-tab">90 天</button></div></div>
      <div class="chart-area"><div data-chart="dashboard-network" style="width:100%;height:100%"></div></div>
      <div class="card-footer" style="display:flex;gap:20px;font-size:11.5px;color:var(--text-muted)"><span style="display:flex;align-items:center;gap:5px"><span style="width:10px;height:3px;background:var(--primary);border-radius:2px;display:inline-block"></span> 课程访问</span><span style="display:flex;align-items:center;gap:5px"><span style="width:10px;height:3px;background:var(--azure);border-radius:2px;display:inline-block;opacity:.6"></span> 学习记录</span></div>
    </div>
    <div class="card">
      <div class="card-header"><div><div class="card-title">近期动态</div><div class="card-subtitle">教务系统模拟消息</div></div></div>
      <div class="card-body" style="padding:8px 16px"><ul class="activity-list">
        <li class="activity-item"><div class="activity-avatar" style="background:linear-gradient(135deg,var(--primary),var(--primary-dk))">高</div><div><div class="activity-body"><strong>高等数学</strong> 发布第 8 次课后作业</div><div class="activity-time">2 分钟前</div></div></li>
        <li class="activity-item"><div class="activity-avatar" style="background:linear-gradient(135deg,var(--blue),#0550a0)">软</div><div><div class="activity-body"><strong>软件工程</strong> 完成期末项目分组</div><div class="activity-time">18 分钟前</div></div></li>
        <li class="activity-item"><div class="activity-avatar" style="background:linear-gradient(135deg,var(--green),#1a8a32)">数</div><div><div class="activity-body"><strong>数据库原理</strong> 作业提交率达到 95%</div><div class="activity-time">45 分钟前</div></div></li>
        <li class="activity-item"><div class="activity-avatar" style="background:linear-gradient(135deg,var(--yellow),#c97f00)">通</div><div><div class="activity-body"><strong>教务处</strong> 发布期末考试安排</div><div class="activity-time">1 小时前</div></div></li>
      </ul></div>
    </div>
  </div>

  <div class="row col-8-4">
    <div class="card"><div class="card-header"><div><div class="card-title">重点课程进度</div><div class="card-subtitle">本学期课程进度概览</div></div><a class="btn btn-outline btn-sm" href="courses.html">全部课程 →</a></div><div class="card-body p-0"><div class="table-responsive"><table class="table"><thead><tr><th>课程</th><th>教师</th><th>进度</th><th>作业提交率</th><th>状态</th></tr></thead><tbody>
      <tr><td class="cell-strong">Web 前端开发</td><td>陈老师</td><td>第 14 周</td><td><div class="progress-thin"><div class="bar" style="width:94%;background:var(--green)"></div></div></td><td><span class="status status-green">正常</span></td></tr>
      <tr><td class="cell-strong">数据库原理</td><td>王老师</td><td>第 13 周</td><td><div class="progress-thin"><div class="bar" style="width:88%;background:var(--primary)"></div></div></td><td><span class="status status-green">正常</span></td></tr>
      <tr><td class="cell-strong">软件工程</td><td>刘老师</td><td>第 15 周</td><td><div class="progress-thin"><div class="bar" style="width:76%;background:var(--yellow)"></div></div></td><td><span class="status status-yellow">待跟进</span></td></tr>
      <tr><td class="cell-strong">计算机网络</td><td>赵老师</td><td>第 12 周</td><td><div class="progress-thin"><div class="bar" style="width:91%;background:var(--blue)"></div></div></td><td><span class="status status-blue">复习中</span></td></tr>
    </tbody></table></div></div></div>
    <div class="card"><div class="card-header"><div><div class="card-title">作业完成占比</div><div class="card-subtitle">已交 / 未交 / 延期</div></div></div><div class="card-body"><div class="donut-block"><div class="donut-svg"><div data-chart="device-usage" style="width:100%;height:100%"></div><div class="donut-center-label"><div class="num">92%</div><div class="sub">提交率</div></div></div><div class="donut-legend"><div><span style="background:var(--primary)"></span> 已提交</div><div><span style="background:var(--azure)"></span> 已批改</div><div><span style="background:var(--yellow)"></span> 待提交</div><div><span style="background:var(--purple)"></span> 延期</div></div></div></div></div>
  </div>
'''

def table_page(title, page_key, breadcrumb, pretitle, heading, actions, cards, table_title, subtitle, headers, rows):
    card_html = ''.join(cards)
    header_html = ''.join(f'<th>{h}</th>' for h in headers)
    row_html = ''.join('<tr>' + ''.join(c for c in row) + '</tr>' for row in rows)
    return page(title, page_key, breadcrumb, f'''
  <div class="page-header"><div class="page-header-row"><div><div class="page-pretitle">{pretitle}</div><h1 class="page-title">{heading}</h1></div><div class="page-actions">{actions}</div></div></div>
  <div class="row col-3">{card_html}</div>
  <div class="card"><div class="card-header"><div><div class="card-title">{table_title}</div><div class="card-subtitle">{subtitle}</div></div><div class="input-group" style="max-width:240px"><input class="form-control" placeholder="搜索关键字"></div></div><div class="card-body p-0"><div class="table-responsive"><table class="table"><thead><tr>{header_html}</tr></thead><tbody>{row_html}</tbody></table></div></div></div>
''')

cards_courses = [
    '<div class="card"><div class="stat"><div class="stat-icon teal"></div><div class="stat-content"><div class="stat-label">开课数量</div><div class="stat-value-row"><span class="stat-value">36</span></div><div class="stat-subtext">本学期课程总数</div></div></div></div>',
    '<div class="card"><div class="stat"><div class="stat-icon blue"></div><div class="stat-content"><div class="stat-label">平均课时</div><div class="stat-value-row"><span class="stat-value">48</span></div><div class="stat-subtext">每门课程平均学时</div></div></div></div>',
    '<div class="card"><div class="stat"><div class="stat-icon green"></div><div class="stat-content"><div class="stat-label">正常运行</div><div class="stat-value-row"><span class="stat-value">32</span></div><div class="stat-subtext">4 门课程需跟进</div></div></div></div>',
]
courses_rows = [
    ['<td class="cell-mono">C101</td>', '<td class="cell-strong">Web 前端开发</td>', '<td>陈老师</td>', '<td>3.0</td>', '<td>周一 1-2 节</td>', '<td>实训楼 302</td>', '<td><span class="status status-green">正常</span></td>'],
    ['<td class="cell-mono">C102</td>', '<td class="cell-strong">数据库原理</td>', '<td>王老师</td>', '<td>3.5</td>', '<td>周二 3-4 节</td>', '<td>综合楼 B201</td>', '<td><span class="status status-green">正常</span></td>'],
    ['<td class="cell-mono">C103</td>', '<td class="cell-strong">软件工程</td>', '<td>刘老师</td>', '<td>3.0</td>', '<td>周三 5-6 节</td>', '<td>综合楼 A305</td>', '<td><span class="status status-yellow">待跟进</span></td>'],
    ['<td class="cell-mono">C104</td>', '<td class="cell-strong">计算机网络</td>', '<td>赵老师</td>', '<td>3.0</td>', '<td>周四 1-2 节</td>', '<td>实验楼 104</td>', '<td><span class="status status-blue">复习中</span></td>'],
    ['<td class="cell-mono">C105</td>', '<td class="cell-strong">Java 程序设计</td>', '<td>孙老师</td>', '<td>4.0</td>', '<td>周五 3-4 节</td>', '<td>机房 506</td>', '<td><span class="status status-green">正常</span></td>'],
]

cards_students = [
    '<div class="card"><div class="stat"><div class="stat-icon blue"></div><div class="stat-content"><div class="stat-label">学生总数</div><div class="stat-value-row"><span class="stat-value">1,248</span></div><div class="stat-subtext">18 个教学班</div></div></div></div>',
    '<div class="card"><div class="stat"><div class="stat-icon green"></div><div class="stat-content"><div class="stat-label">正常学习</div><div class="stat-value-row"><span class="stat-value">1,196</span></div><div class="stat-subtext">占比 95.8%</div></div></div></div>',
    '<div class="card"><div class="stat"><div class="stat-icon yellow"></div><div class="stat-content"><div class="stat-label">待审核</div><div class="stat-value-row"><span class="stat-value">32</span></div><div class="stat-subtext">信息待完善</div></div></div></div>',
]
students_rows = [
    ['<td class="cell-mono">20240101</td>', '<td><div class="cell-customer"><div class="cell-avatar" style="background:var(--primary)">张</div><span class="cell-strong">张明</span></div></td>', '<td>软件 2401</td>', '<td>软件工程</td>', '<td>138****1024</td>', '<td><span class="status status-green">正常</span></td>'],
    ['<td class="cell-mono">20240102</td>', '<td><div class="cell-customer"><div class="cell-avatar" style="background:var(--blue)">李</div><span class="cell-strong">李雨晴</span></div></td>', '<td>软件 2401</td>', '<td>软件工程</td>', '<td>139****2218</td>', '<td><span class="status status-green">正常</span></td>'],
    ['<td class="cell-mono">20240215</td>', '<td><div class="cell-customer"><div class="cell-avatar" style="background:var(--purple)">王</div><span class="cell-strong">王浩</span></div></td>', '<td>计科 2402</td>', '<td>计算机科学</td>', '<td>137****8801</td>', '<td><span class="status status-yellow">待审核</span></td>'],
    ['<td class="cell-mono">20240308</td>', '<td><div class="cell-customer"><div class="cell-avatar" style="background:var(--green)">赵</div><span class="cell-strong">赵一诺</span></div></td>', '<td>网工 2401</td>', '<td>网络工程</td>', '<td>136****9345</td>', '<td><span class="status status-blue">请假</span></td>'],
]

homework_body = '''
  <div class="page-header"><div class="page-header-row"><div><div class="page-pretitle">Homework</div><h1 class="page-title">作业统计</h1></div><div class="page-actions"><button class="btn btn-outline">下载报表</button><button class="btn btn-primary">发布作业</button></div></div></div>
  <div class="row col-8-4"><div class="card"><div class="card-header"><div><div class="card-title">各课程作业提交情况</div><div class="card-subtitle">柱状图为模板演示图表</div></div></div><div class="chart-area" style="height:300px"><div data-chart="sales-bar" style="width:100%;height:100%"></div></div></div><div class="card"><div class="card-header"><div><div class="card-title">总体完成率</div><div class="card-subtitle">静态统计</div></div></div><div class="card-body"><div class="donut-block"><div class="donut-svg"><div data-chart="traffic-donut" style="width:100%;height:100%"></div><div class="donut-center-label"><div class="num">92%</div><div class="sub">已提交</div></div></div><div class="donut-legend"><div><span style="background:var(--primary)"></span> 已提交</div><div><span style="background:var(--azure)"></span> 已批改</div><div><span style="background:var(--yellow)"></span> 待提交</div><div><span style="background:var(--purple)"></span> 延期</div></div></div></div></div></div>
  <div class="card"><div class="card-header"><div><div class="card-title">作业明细</div><div class="card-subtitle">各课程最近一次作业提交情况</div></div></div><div class="card-body p-0"><div class="table-responsive"><table class="table"><thead><tr><th>作业名称</th><th>所属课程</th><th>截止时间</th><th>已提交</th><th>未提交</th><th>提交率</th><th>状态</th></tr></thead><tbody>
    <tr><td class="cell-strong">HTML/CSS 页面设计</td><td>Web 前端开发</td><td>2026-06-02</td><td>116</td><td>4</td><td><div class="progress-thin"><div class="bar" style="width:97%;background:var(--green)"></div></div></td><td><span class="status status-green">良好</span></td></tr>
    <tr><td class="cell-strong">SQL 查询练习</td><td>数据库原理</td><td>2026-06-04</td><td>108</td><td>12</td><td><div class="progress-thin"><div class="bar" style="width:90%;background:var(--primary)"></div></div></td><td><span class="status status-green">正常</span></td></tr>
    <tr><td class="cell-strong">需求分析文档</td><td>软件工程</td><td>2026-06-06</td><td>91</td><td>29</td><td><div class="progress-thin"><div class="bar" style="width:76%;background:var(--yellow)"></div></div></td><td><span class="status status-yellow">需提醒</span></td></tr>
    <tr><td class="cell-strong">网络拓扑实验</td><td>计算机网络</td><td>2026-06-08</td><td>112</td><td>8</td><td><div class="progress-thin"><div class="bar" style="width:93%;background:var(--blue)"></div></div></td><td><span class="status status-blue">批改中</span></td></tr>
  </tbody></table></div></div></div>
'''

notices_body = '''
  <div class="page-header"><div class="page-header-row"><div><div class="page-pretitle">Notices</div><h1 class="page-title">通知公告</h1></div><div class="page-actions"><button class="btn btn-outline">全部已读</button><button class="btn btn-primary">发布公告</button></div></div></div>
  <div class="row col-2">
    <div class="card"><div class="card-header"><div><div class="card-title">期末考试安排</div><div class="card-subtitle">教务处 · 置顶</div></div><span class="status status-red">重要</span></div><div class="card-body"><p style="font-size:13px;color:var(--text-secondary);line-height:1.7;margin:0">各班级请于本周五前确认期末考试时间、考场和监考安排，学生可在课程管理系统查看个人考试信息。</p></div></div>
    <div class="card"><div class="card-header"><div><div class="card-title">Web 前端开发作业提醒</div><div class="card-subtitle">课程中心 · 2 小时前</div></div><span class="status status-yellow">提醒</span></div><div class="card-body"><p style="font-size:13px;color:var(--text-secondary);line-height:1.7;margin:0">请尚未提交课程任务的同学在截止日期前完成上传，教师将根据页面结构、交互效果和代码规范进行评分。</p></div></div>
    <div class="card"><div class="card-header"><div><div class="card-title">课程资料归档通知</div><div class="card-subtitle">管理员 · 今天</div></div><span class="status status-blue">公告</span></div><div class="card-body"><p style="font-size:13px;color:var(--text-secondary);line-height:1.7;margin:0">任课教师需上传课程大纲、教学进度表、作业评分标准等材料，系统将按课程编号统一归档。</p></div></div>
    <div class="card"><div class="card-header"><div><div class="card-title">系统维护说明</div><div class="card-subtitle">信息中心 · 昨天</div></div><span class="status status-green">完成</span></div><div class="card-body"><p style="font-size:13px;color:var(--text-secondary);line-height:1.7;margin:0">系统数据已完成更新，课程、学生、作业和公告信息均可在对应栏目中查看。</p></div></div>
  </div>
'''

profile_body = '''
  <div class="page-header"><div class="page-header-row"><div><div class="page-pretitle">Profile</div><h1 class="page-title">个人中心</h1></div><div class="page-actions"><a class="btn btn-outline" href="login.html" onclick="localStorage.removeItem('courseAdminLoggedIn')">退出登录</a></div></div></div>
  <div class="row col-4-8"><div class="card"><div class="card-body" style="text-align:center;padding:32px"><div style="width:88px;height:88px;border-radius:50%;background:var(--primary);color:#fff;display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:700;margin:0 auto 16px">管</div><div style="font-size:18px;font-weight:700;color:var(--text);margin-bottom:4px">管理员</div><div style="font-size:13px;color:var(--text-muted);margin-bottom:16px">教务管理 / 系统管理员</div><div class="progress-thin"><div class="bar" style="width:86%;background:var(--primary)"></div></div><div style="font-size:12px;color:var(--text-muted);margin-top:8px">课程资料完善度 86%</div></div></div><div class="card"><div class="card-header"><div><div class="card-title">系统说明</div><div class="card-subtitle">系统基本信息</div></div></div><div class="card-body"><div class="row col-2" style="margin-bottom:0"><div><div style="font-size:12px;color:var(--text-muted);margin-bottom:4px">项目名称</div><div class="cell-strong">校园课程管理系统</div></div><div><div style="font-size:12px;color:var(--text-muted);margin-bottom:4px">项目类型</div><div class="cell-strong">课程信息管理</div></div><div><div style="font-size:12px;color:var(--text-muted);margin-bottom:4px">登录规则</div><div class="cell-strong">账号密码登录</div></div><div><div style="font-size:12px;color:var(--text-muted);margin-bottom:4px">技术栈</div><div class="cell-strong">HTML / SCSS / JavaScript / Vite / ECharts</div></div><div><div style="font-size:12px;color:var(--text-muted);margin-bottom:4px">最近登录</div><div class="cell-strong">2026-05-26 19:38</div></div><div><div style="font-size:12px;color:var(--text-muted);margin-bottom:4px">数据来源</div><div class="cell-strong">本地课程数据</div></div></div></div></div></div>
  <div class="card"><div class="card-header"><div><div class="card-title">功能完成情况</div><div class="card-subtitle">系统功能模块</div></div></div><div class="card-body p-0"><div class="table-responsive"><table class="table"><thead><tr><th>模块</th><th>页面</th><th>说明</th><th>完成状态</th></tr></thead><tbody><tr><td>登录模块</td><td>login.html</td><td>账号密码登录，记录登录状态</td><td><span class="status status-green">已完成</span></td></tr><tr><td>数据看板</td><td>index.html</td><td>展示课程、学生、教师、作业提交率</td><td><span class="status status-green">已完成</span></td></tr><tr><td>课程管理</td><td>courses.html</td><td>课程列表和课程状态</td><td><span class="status status-green">已完成</span></td></tr><tr><td>学生管理</td><td>students.html</td><td>学生名单和学习状态</td><td><span class="status status-green">已完成</span></td></tr><tr><td>作业统计</td><td>homework.html</td><td>作业提交率和统计图表</td><td><span class="status status-green">已完成</span></td></tr><tr><td>通知公告</td><td>notices.html</td><td>公告卡片和系统提示</td><td><span class="status status-green">已完成</span></td></tr></tbody></table></div></div></div>
'''

pages = {
    'index.html': page('数据看板', 'dashboard', '首页 | 数据看板', index_body),
    'courses.html': table_page('课程管理', 'courses', '首页 | 课程管理', 'Courses', '课程管理', '<button class="btn btn-outline">导出表格</button><button class="btn btn-primary">新增课程</button>', cards_courses, '课程列表', '本学期课程基础信息', ['课程编号', '课程名称', '任课教师', '学分', '上课时间', '教室', '状态'], courses_rows),
    'students.html': table_page('学生管理', 'students', '首页 | 学生管理', 'Students', '学生管理', '<button class="btn btn-outline">批量导入</button><button class="btn btn-primary">添加学生</button>', cards_students, '学生名单', '学生基础信息与学习状态', ['学号', '姓名', '班级', '专业', '联系电话', '学习状态'], students_rows),
    'homework.html': page('作业统计', 'homework', '首页 | 作业统计', homework_body),
    'notices.html': page('通知公告', 'notices', '首页 | 通知公告', notices_body),
    'profile.html': page('个人中心', 'profile', '首页 | 个人中心', profile_body),
}

for filename, content in pages.items():
    (PRODUCTION / filename).write_text(content, encoding='utf-8')

print(f'Wrote {len(pages)} UTF-8 pages')
