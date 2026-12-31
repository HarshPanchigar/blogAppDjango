
# PublishHub

**Role-Based Content Management System (CMS)**

A multi-user blogging and content publishing platform built with Django, designed to streamline content management, editorial workflows, and role-based access control.

[![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-092E20?style=flat&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-7952B3?style=flat&logo=bootstrap&logoColor=white)](https://getbootstrap.com/)
[![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat&logo=html5&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/HTML)
[![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat&logo=css&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/CSS)

![Status](https://img.shields.io/badge/Status-In%20Development-64748B?style=flat)

## <img src="https://api.iconify.design/lucide/book-open.svg?color=%237d8590" width="22" height="22" alt="" /> Overview

PublishHub is a role-based content management system that combines a public-facing blogging platform with a centralized management dashboard.

The platform enables administrators, managers, and editors to create, organize, and publish content while maintaining controlled access through Django's authentication and authorization system.

## <img src="https://api.iconify.design/lucide/layers.svg?color=%237d8590" width="22" height="22" alt="" /> Key Features

- **Content Management** — Create, edit, publish, and organize blog posts.
- **Role-Based Access Control** — Manage user roles, permissions, and protected resources.
- **Management Dashboard** — Centralized interface for managing content, categories, and users.
- **Authentication & Authorization** — Secure user registration, login, and access management.
- **Content Discovery** — Featured articles, category-based filtering, and keyword search.
- **Comment System** — Article discussions for authenticated users.
- **Responsive Interface** — Accessible and responsive layouts built with Bootstrap.

## <img src="https://api.iconify.design/lucide/shield-check.svg?color=%237d8590" width="22" height="22" alt="" /> Roles and Permissions

| Role | Access Scope |
| :--- | :--- |
| Administrator | Full system access and administration |
| Manager | User, category, and content management |
| Editor | Content creation, editing, and publishing within assigned permissions |
| Registered User | Browse content and submit comments |
| Guest | Access publicly available content |

## <img src="https://api.iconify.design/lucide/code-2.svg?color=%237d8590" width="22" height="22" alt="" /> Technology Stack

| Layer | Technology |
| :--- | :--- |
| Backend | Python, Django |
| Frontend | HTML5, CSS3, Bootstrap |
| Template Engine | Django Template Language |
| Data Access | Django ORM |
| Authentication | Django Authentication System |
| Architecture | Model-View-Template (MVT) |
| Version Control | Git, GitHub |

## <img src="https://api.iconify.design/lucide/terminal.svg?color=%237d8590" width="22" height="22" alt="" /> Getting Started

### Prerequisites

- Python
- pip
- Git

### Installation

Clone the repository:

```bash
git clone https://github.com/HarshPanchigar/blogDjango.git
cd blogDjango
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment:

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

Install project dependencies:

```bash
pip install -r requirements.txt
```

Apply database migrations:

```bash
python manage.py migrate
```

Create an administrator account:

```bash
python manage.py createsuperuser
```

Start the development server:

```bash
python manage.py runserver
```

<!-- ### Application URLs

| Service | URL |
| :--- | :--- |
| Website | http://127.0.0.1:8000/ |
| Admin Panel | http://127.0.0.1:8000/admin/ | -->

## <img src="https://api.iconify.design/lucide/activity.svg?color=%237d8590" width="22" height="22" alt="" /> Project Status

PublishHub is currently under active development. The documented features represent the intended project scope.

## <img src="https://api.iconify.design/lucide/user-round.svg?color=%237d8590" width="22" height="22" alt="" /> Maintainer

**Harsh Panchigar**

[![GitHub](https://img.shields.io/badge/GitHub-HarshPanchigar-181717?style=flat&logo=github&logoColor=white)](https://github.com/HarshPanchigar)

---

<div align="center">
    Built with Python and Django.
</div>
