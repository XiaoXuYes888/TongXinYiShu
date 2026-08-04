# 童心艺术馆 - ChildrenArtGallery

儿童艺术作品展示平台

## 技术栈

- **后端**: Django + Django REST Framework
- **前端**: Vue 3 + Element Plus + Vite

## 项目结构

`
ChildrenArtGallery/
├── backend/           # Django 后端
│   ├── config/        # 项目配置
│   ├── artworks/      # 作品管理 app
│   ├── users/         # 用户管理 app
│   └── manage.py
├── ui /               # Vue 前端
│   ├── src/
│   │   ├── api/       # API 接口
│   │   ├── components/# 组件
│   │   ├── router/    # 路由
│   │   ├── store/     # 状态管理
│   │   ├── styles/    # 样式
│   │   ├── utils/     # 工具函数
│   │   └── views/     # 页面
│   └── package.json
└── docs/              # 文档
`

## 快速开始

### 后端

`ash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
`

### 前端

`ash
cd frontend
npm install
npm run dev
`

## 访问地址

- 前端: http://localhost:3000
- 后端 API: http://localhost:8000/api/
- 后台管理: http://localhost:8000/admin/