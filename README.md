# 🎨 童心艺术馆 · ChildrenArtGallery

> 让每个孩子的艺术天赋自由绽放 —— 面向少儿艺术培训机构的全栈展示与报名平台。

一个集**作品展示、课程报名、师资介绍、家长评价、招聘信息、VIP 会员**于一体的儿童艺术教育平台，前后端分离架构，后台支持站点级多租户配置（品牌、联系方式、主题色、背景图等均可后台维护）。

---

## ✨ 功能特性

- 🖼️ **作品展示** —— 分类浏览儿童艺术作品，支持作品详情、家长评价
- 📚 **课程报名** —— 课程列表、详情、在线报名，进度条实时反映报名人数
- 👨‍🏫 **师资力量** —— 教师介绍与展示
- 👶 **用户中心** —— 注册登录、个人信息、我的课程、修改密码
- 👑 **VIP 会员** —— 会员权益、营养餐、续费管理
- 💼 **招聘信息** —— 岗位发布与展示
- 📝 **意见反馈** —— 家长留言反馈
- ⚙️ **站点配置** —— 后台可视化配置品牌信息、联系方式、主题色、轮播图、背景素材
- 🌓 **中英双语 + 明暗主题** —— 内置 i18n 与主题切换

---

## 🛠️ 技术栈

### 后端
| 技术 | 说明 |
| --- | --- |
| **Django 4.2** | Web 框架 |
| **Django REST Framework** | RESTful API |
| **SimpleJWT** | JWT 身份认证 |
| **django-filter** | 接口过滤 |
| **django-cors-headers** | 跨域支持 |
| **django-unfold** | 现代化后台管理界面 |
| **MySQL** | 关系型数据库 |
| **Pillow** | 图片处理 |

### 前端
| 技术 | 说明 |
| --- | --- |
| **Vue 3** | 渐进式前端框架（Composition API） |
| **Element Plus** | UI 组件库 |
| **Vue Router 4** | 路由 |
| **Pinia** | 状态管理 |
| **Axios** | HTTP 请求 |
| **Vite 5** | 构建工具 |
| **unplugin-auto-import / unplugin-vue-components** | 自动导入与按需注册 |

---

## 📁 项目结构

```text
ChildrenArtGallery/
├── backend/                      # Django 后端
│   ├── config/                   # 项目配置
│   │   └── settings/
│   │       ├── dev.py            # 开发环境配置
│   │       └── prod.py           # 生产环境配置（环境变量驱动）
│   ├── artworks/                 # 作品管理
│   ├── courses/                  # 课程 / 报名 / 教师 / 评价
│   ├── users/                    # 用户与认证
│   ├── jobs/                     # 招聘信息
│   ├── siteconfig/               # 站点配置（多租户准备）
│   ├── templates/                # 后台模板
│   ├── static/                   # 静态资源
│   ├── locale/                   # 国际化
│   ├── requirements.txt          # Python 依赖
│   └── manage.py
├── ui/                           # Vue 前端
│   ├── src/
│   │   ├── api/                  # 接口封装
│   │   ├── assets/               # 静态资源
│   │   ├── components/           # 公共组件（布局等）
│   │   ├── router/               # 路由配置
│   │   ├── store/                # Pinia 状态（user/site/lang/theme）
│   │   ├── styles/               # 全局样式
│   │   ├── utils/                # 工具函数
│   │   └── views/                # 页面（首页/课程/作品/登录等）
│   ├── vite.config.js
│   └── package.json
├── docs/                         # 项目文档
│   └── 多租户配置化清单.md
├── .gitignore
└── README.md
```

---

## 🚀 快速开始

### 环境要求

- **Python** 3.10+
- **Node.js** 18+（推荐 20+）
- **MySQL** 8.0

### 1️⃣ 准备数据库

创建 MySQL 数据库：

```sql
CREATE DATABASE yishuguan CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

数据库连接信息可在 `backend/config/settings/dev.py` 中按需修改（默认连接本地 `127.0.0.1:3306`，库名 `yishuguan`）。

### 2️⃣ 启动后端

```bash
cd backend

# 创建并激活虚拟环境
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 执行数据库迁移
python manage.py migrate

# 创建超级用户（用于登录后台）
python manage.py createsuperuser

# 启动开发服务器
python manage.py runserver
```

### 3️⃣ 启动前端

```bash
cd ui

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

### 4️⃣ 访问应用

| 地址 | 说明 |
| --- | --- |
| http://localhost:3000 | 前台首页（Vue） |
| http://localhost:8000/api/ | 后端 REST API |
| http://localhost:8000/admin/ | 后台管理（Unfold） |

> 前端开发服务器已配置代理，`/api` 与 `/media` 请求会自动转发到 `http://127.0.0.1:8000`，无需额外处理跨域。

---

## 📦 构建部署

### 前端打包

```bash
cd ui
npm run build      # 产物输出到 ui/dist/
```

### 后端生产配置

生产环境使用 `prod.py`，通过环境变量注入敏感配置：

```bash
export DJANGO_SETTINGS_MODULE=config.settings.prod
export DJANGO_SECRET_KEY="你的强随机密钥"
export DB_NAME=yishuguan
export DB_USER=你的数据库用户
export DB_PASSWORD=你的数据库密码
export DB_HOST=127.0.0.1

python manage.py migrate
python manage.py collectstatic --noinput
```

---

## 🔧 核心模块说明

| 模块 | 说明 |
| --- | --- |
| `artworks` | 艺术作品分类与展示 |
| `courses` | 课程、教师、报名记录、课程安排、家长评价 |
| `users` | 用户注册登录、个人信息、VIP 会员、JWT 认证 |
| `jobs` | 招聘岗位发布 |
| `siteconfig` | 站点全局配置（品牌、联系、主题色、轮播、背景素材） |

### 站点配置（多租户准备）

所有租户相关的内容（站点名称、Logo、客服电话、地址、工作时间、微信二维码、主题色、首页轮播图、页面背景图等）均可在后台「系统管理 → 站点配置」可视化维护，前端通过 `GET /api/siteconfig/` 动态读取，**无需改代码即可适配不同机构**。详见 [`docs/多租户配置化清单.md`](docs/多租户配置化清单.md)。

---

## 📄 许可证

本项目仅供学习与个人使用。

---

<p align="center">made with ❤️ for kids' art</p>
