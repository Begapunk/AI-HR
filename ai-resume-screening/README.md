# AI-Powered Resume Screening System (AI简历筛选系统)

## Project Introduction / 项目介绍

This project is an AI-powered resume screening system designed to streamline the hiring process for HR professionals. It allows users to upload candidate resumes (PDF or DOCX), parse them into structured information, input job descriptions, and then match and rank candidates based on AI embeddings. The system provides a ranked list of candidates, along with detailed insights and AI explanations for their match scores.

This system is built with a modern full-stack architecture, leveraging Python FastAPI for the backend, Next.js with React for the frontend, and Docker for containerization. The AI core uses `sentence-transformers` for embedding generation and cosine similarity for matching, with FAISS for efficient vector search (though a simplified version is implemented for this portfolio project).

--- 

本项目是一个由AI驱动的简历筛选系统，旨在简化HR专业人员的招聘流程。它允许用户上传候选人简历（PDF或DOCX格式），将其解析为结构化信息，输入职位描述，然后根据AI嵌入进行匹配和排名。系统提供了一个按匹配度排序的候选人列表，并附带详细的洞察和AI解释。

本系统采用现代全栈架构构建，后端使用Python FastAPI，前端使用Next.js和React，并利用Docker进行容器化。AI核心使用`sentence-transformers`进行嵌入生成和余弦相似度进行匹配，并结合FAISS进行高效向量搜索（本项目中实现了简化版本）。

## Architecture Diagram / 架构图

![Architecture Diagram Placeholder](docs/architecture.png)

*(A detailed architecture diagram illustrating the flow from resume upload to candidate ranking will be placed here.)*

*(此处将放置详细的架构图，展示从简历上传到候选人排名的整个流程。)*

## Tech Stack / 技术栈

| Component     | Technology                                    | Description / 描述                               |
| :------------ | :-------------------------------------------- | :------------------------------------------------- |
| **Backend**   | Python, FastAPI, PostgreSQL, SQLAlchemy       | RESTful API, ORM, Database Management / RESTful API, ORM, 数据库管理 |
| **AI Engine** | FAISS, sentence-transformers                  | Resume and JD embedding, similarity calculation / 简历和职位描述嵌入，相似度计算 |
| **Frontend**  | React, Next.js, TailwindCSS                   | User Interface, Server-Side Rendering, Styling / 用户界面，服务器端渲染，样式设计 |
| **Storage**   | MinIO                                         | Local object storage for resumes / 本地对象存储，用于存储简历 |
| **Container** | Docker, Docker Compose                        | Containerization and Orchestration / 容器化和编排 |

## Setup Instructions / 设置说明

Follow these steps to get the AI-Powered Resume Screening System up and running on your local machine.

请按照以下步骤在您的本地机器上启动并运行AI简历筛选系统。

### Prerequisites / 前提条件

- Docker and Docker Compose installed
- 已安装 Docker 和 Docker Compose

### 1. Clone the repository / 克隆仓库

```bash
git clone https://github.com/your-username/ai-resume-screening.git
cd ai-resume-screening
```

**Note**: Please replace `https://github.com/your-username/ai-resume-screening.git` with the actual project repository URL.

**注意**：请将 `https://github.com/your-username/ai-resume-screening.git` 替换为实际的项目仓库地址。

### 2. Configure Environment Variables / 配置环境变量

Create a `.env` file in the root directory of the project (where `docker-compose.yml` is located) and populate it with the following:

在项目根目录（即 `docker-compose.yml` 所在的目录）下创建一个名为 `.env` 的文件，并填充以下内容：

```dotenv
DATABASE_URL="postgresql://user:password@db:5432/resumes"
DATABASE_USER="user"
DATABASE_PASSWORD="password"
DATABASE_NAME="resumes"

MINIO_ENDPOINT="minio:9000"
MINIO_ACCESS_KEY="minioadmin"
MINIO_SECRET_KEY="minioadmin"
MINIO_BUCKET_NAME="resumes"

NEXT_PUBLIC_API_URL="http://localhost:8000/api"
```

### 3. Build and Run with Docker Compose / 使用 Docker Compose 构建并运行

Navigate to the root directory of the project and run:

进入项目根目录并运行：

```bash
docker-compose up --build
```

This command will:
- Build the Docker images for the backend and frontend.
- Start the PostgreSQL database, MinIO object storage, FastAPI backend, and Next.js frontend services.

此命令将执行以下操作：
- 构建后端和前端的 Docker 镜像。
- 启动 PostgreSQL 数据库、MinIO 对象存储、FastAPI 后端和 Next.js 前端服务。

### 4. Access the Application / 访问应用程序

- **Frontend / 前端应用:** Open your browser and navigate to `http://localhost:3000`
- **Backend API (Swagger UI) / 后端API (Swagger UI):** Access the API documentation at `http://localhost:8000/docs`
- **MinIO Console / MinIO 控制台:** Access the MinIO dashboard at `http://localhost:9001` (Use `MINIO_ACCESS_KEY` and `MINIO_SECRET_KEY` from your `.env` file to log in).

## Screenshots / 屏幕截图

*(Screenshots of the application's key features will be placed here.)*

*(此处将放置应用程序主要功能的屏幕截图。)*

- **Dashboard / 仪表盘:**
  ![Dashboard Screenshot Placeholder](docs/screenshots/dashboard.png)

- **Resume Upload / 简历上传:**
  ![Resume Upload Screenshot Placeholder](docs/screenshots/upload.png)

- **Candidate Ranking / 候选人排名:**
  ![Candidate Ranking Screenshot Placeholder](docs/screenshots/ranking.png)

- **Candidate Detail / 候选人详情:**
  ![Candidate Detail Screenshot Placeholder](docs/screenshots/detail.png)

## Future Improvements / 未来改进

- **Advanced Resume Parsing / 高级简历解析:** Integrate more robust NLP libraries (e.g., SpaCy, NLTK) or specialized resume parsing APIs for higher accuracy and extraction of more detailed fields. / 集成更强大的NLP库（例如SpaCy，NLTK）或专业的简历解析API，以提高准确性并提取更详细的字段。
- **FAISS Integration / FAISS 集成:** Fully integrate FAISS for highly efficient similarity search, especially for large datasets of resumes. / 完全集成FAISS，以实现高效的相似度搜索，特别是对于大型简历数据集。
- **User Authentication & Authorization / 用户认证与授权:** Implement secure user management for HR personnel. / 为HR人员实现安全的用户管理。
- **Job Description Parsing / 职位描述解析:** Automatically extract key skills and requirements from job descriptions. / 自动从职位描述中提取关键技能和要求。
- **Feedback Loop for AI Model / AI模型反馈循环:** Allow HR to provide feedback on match quality to fine-tune the AI model. / 允许HR提供匹配质量反馈，以微调AI模型。
- **Scalability / 可扩展性:** Implement message queues (e.g., RabbitMQ, Kafka) for asynchronous processing of resume uploads and matching tasks. / 实施消息队列（例如RabbitMQ，Kafka），用于简历上传和匹配任务的异步处理。
- **Cloud Deployment / 云部署:** Provide configurations and instructions for deploying the application to cloud platforms (AWS, GCP, Azure). / 提供将应用程序部署到云平台（AWS，GCP，Azure）的配置和说明。
- **Unit and Integration Tests / 单元和集成测试:** Add comprehensive test suites for both backend and frontend components. / 为后端和前端组件添加全面的测试套件。
- **Frontend Enhancements / 前端增强:** Improve UI/UX, add search/filter capabilities for candidates and jobs, and implement real-time updates. / 改进UI/UX，为候选人和职位添加搜索/过滤功能，并实现实时更新。
