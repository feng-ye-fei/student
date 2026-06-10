# 🎓 学生管理系统 (Student Management System)

[![Java](https://img.shields.io/badge/Java-25-orange.svg)](https://www.oracle.com/java/)
[![Spring Boot](https://img.shields.io/badge/Spring%20Boot-4.0.6-brightgreen.svg)](https://spring.io/projects/spring-boot)
[![MyBatis-Plus](https://img.shields.io/badge/MyBatis--Plus-3.5.15-blue.svg)](https://baomidou.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> 🌟 基于 Spring Boot 4.0 + MyBatis-Plus 开发的轻量级学生管理系统，适合初学者学习参考。

## 📖 项目简介

这是一个功能完整的学生信息管理系统，实现了学生的增删改查（CRUD）核心功能。项目采用经典的 MVC 三层架构设计，代码结构清晰，注释详细，非常适合作为 Spring Boot 入门练手项目。

### ✨ 主要特性

- ✅ **学生信息查询** - 支持列表展示和条件搜索
- ✅ **学生信息添加** - 表单验证和数据持久化
- ✅ **学生信息编辑** - 数据回显和更新操作
- ✅ **学生信息删除** - 单条删除和批量操作
- ✅ **响应式界面** - 简洁美观的前端页面
- ✅ **RESTful API** - 规范的接口设计

## 🛠️ 技术栈

### 后端技术
- **核心框架**: Spring Boot 4.0.6
- **Web 框架**: Spring WebMVC
- **持久层**: MyBatis-Plus 3.5.15
- **数据库**: MySQL 8.0+
- **数据库驱动**: mysql-connector-j
- **工具库**: Lombok（简化代码）

### 前端技术
- **模板引擎**: Thymeleaf
- **样式**: HTML5 + CSS3
- **交互**: 原生 JavaScript

### 开发工具
- **构建工具**: Maven 3.6+
- **JDK 版本**: Java 25
- **IDE**: IntelliJ IDEA（推荐）

## 📂 项目结构
student/ 
├── src/ 
│ ├── main/ 
│ │ ├── java/com/fyf/student/ 
│ │ │ ├── StudentApplication.java # 启动类 
│ │ │ ├── controller/ # 控制层 
│ │ │ │ └── StudentController.java # 学生控制器 
│ │ │ ├── mapper/ # 数据访问层 
│ │ │ │ └── StudentMapper.java # 学生Mapper接口 
│ │ │ ├── pojo/ # 实体类 
│ │ │ │ └── Student.java # 学生实体 
│ │ │ └── service/ # 业务逻辑层 
│ │ │ ├── StudentService.java # 服务接口 
│ │ │ └── impl/ 
│ │ │ └── StudentServiceImpl.java # 服务实现 
│ │ └── resources/ 
│ │ ├── static/ # 静态资源 
│ │ │ ├── index.html # 首页（学生列表） 
│ │ │ ├── add.html # 添加学生页面 
│ │ │ └── edit.html # 编辑学生页面 
│ │ ├── templates/ # 模板文件 
│ │ └── application.yml # 配置文件 
│ └── test/ # 测试代码 
│ └── java/com/fyf/student/ 
│ └── StudentApplicationTests.java 
├── pom.xml # Maven依赖配置 
├── application-example.yml # 配置文件示例 
└── README.md # 项目说明文档
## 🚀 快速开始

### 前置要求

在开始之前，请确保你的开发环境已安装以下软件：

- ☑️ JDK 25 或更高版本
- ☑️ Maven 3.6+
- ☑️ MySQL 8.0+
- ☑️ Git（可选，用于克隆项目）
- ☑️ IntelliJ IDEA（推荐）或其他 Java IDE

### 安装步骤

#### 1️⃣ 克隆项目
bash 
git clone https://github.com/你的GitHub用户名/student.git 
cd student
#### 2️⃣ 创建数据库

登录 MySQL，执行以下 SQL 命令：
sql 

-- 创建数据库 
CREATE DATABASE IF NOT EXISTS student_manager 
DEFAULT CHARACTER SET utf8mb4 
DEFAULT COLLATE utf8mb4_unicode_ci;

-- 使用数据库 
USE student_manager;

-- 创建学生表 
CREATE TABLE IF NOT EXISTS student ( 
id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '主键ID', 
name VARCHAR(50) NOT NULL COMMENT '姓名', 
sno VARCHAR(20) NOT NULL UNIQUE COMMENT '学号', 
sex VARCHAR(2) COMMENT '性别', age INT COMMENT '年龄', 
class VARCHAR(50) COMMENT '班级', 
create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间', 
update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
)ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='学生信息表';

#### 3️⃣ 配置数据库连接

#### 4️⃣ 编译项目

#### 5️⃣ 运行项目

**方式一：使用 Maven**
**方式二：打包后运行**
**方式三：在 IDEA 中运行**
- 打开 `StudentApplication.java`
- 点击运行按钮 ▶️

#### 6️⃣ 访问系统

浏览器打开：[http://localhost:8080](http://localhost:8080)

## 📸 功能演示

### 首页 - 学生列表
展示所有学生信息，支持搜索和删除操作。

### 添加学生
填写学生信息表单，提交后自动保存到数据库。

### 编辑学生
点击编辑按钮，修改学生信息并保存。

## 🔧 配置说明

### 主要配置文件

`application.yml` 是项目的核心配置文件，主要包含：yaml

### 批量导入学生数据（可选）

项目提供了 Python 脚本用于生成虚拟学生数据：
请查看inputStudentData.py
> ⚠️ 注意：此操作会向数据库插入 900 条测试数据，请谨慎使用。

## 🎯 学习要点

通过这个项目，你可以学习到：

1. **Spring Boot 基础**
   - 项目搭建和配置
   - 自动装配原理
   - Starter 依赖管理

2. **MVC 架构设计**
   - Controller 层：处理 HTTP 请求
   - Service 层：业务逻辑封装
   - Mapper 层：数据持久化操作

3. **MyBatis-Plus 使用**
   - CRUD 基础操作
   - 条件构造器 QueryWrapper
   - 分页查询（可扩展）

4. **前后端交互**
   - RESTful API 设计
   - 表单提交与数据处理
   - 页面跳转与数据回显

5. **开发工具使用**
   - Maven 依赖管理
   - Lombok 简化代码
   - Git 版本控制

## 🐛 常见问题

### Q1: 启动时提示数据库连接失败？
**A:** 检查以下几点：
- MySQL 服务是否启动
- 数据库 `student_manager` 是否已创建
- `application.yml` 中的用户名和密码是否正确
- 端口 3306 是否被防火墙阻止

### Q2: 页面访问 404？
**A:** 确认：
- 项目是否成功启动（查看控制台日志）
- 访问地址是否正确：`http://localhost:8080`
- 端口是否被其他程序占用

### Q3: 中文显示乱码？
**A:** 确保：
- 数据库字符集设置为 `utf8mb4`
- `application.yml` 中 URL 包含 `characterEncoding=utf8`
- HTML 页面包含 `<meta charset="UTF-8">`

### Q4: Lombok 注解不生效？
**A:** 
- IDEA 安装 Lombok 插件
- 启用注解处理器：Settings → Build → Compiler → Annotation Processors → Enable annotation processing

## 📝 后续优化建议

如果你想继续完善这个项目，可以考虑：

- [ ] 添加分页功能（MyBatis-Plus 分页插件）
- [ ] 实现批量删除功能
- [ ] 添加数据验证（JSR-303）
- [ ] 统一返回结果封装
- [ ] 全局异常处理
- [ ] 接口文档（Swagger/Knife4j）
- [ ] 用户登录认证（Spring Security）
- [ ] 导出 Excel 功能
- [ ] 前端使用 Vue.js 重构

## 🤝 贡献指南

欢迎提出问题和改进建议！如果你有任何想法：

1. Fork 本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 👨‍💻 关于作者

**枫叶飞**
- 🎓 大三学生
- 💻 热爱编程，正在学习 Java 后端开发

如果这个项目对你有帮助，欢迎给个 ⭐ Star 支持一下！

## 🙏 致谢

感谢以下开源项目：
- [Spring Boot](https://spring.io/projects/spring-boot)
- [MyBatis-Plus](https://baomidou.com/)
- [Lombok](https://projectlombok.org/)

---

**Happy Coding! 🎉**