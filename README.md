# LangGraph Exploration Project

Проект для исследования возможностей библиотеки **LangGraph** — фреймворка для создания stateful, multi-actor applications с LLM.

##  Описание

Данный проект демонстрирует различные паттерны и возможности LangGraph:
- Создание агентов с инструментами (tools)
- Построение графов состояний (State Graphs)
- Реализация ReAct паттерна (Reason + Act)
- Работа с LangGraph Server через SDK
- Интеграция с различными LLM провайдерами (DeepSeek, OpenAI)

##  Структура проекта

```
├── main.py              # Агент с инструментами через create_agent
├── sqlite.ipynb         # Jupyter ноутбук с примером работы сохронения памяти в sqlite
├── test.ipynb           # Jupyter ноутбук с примером ReAct графа
├── langgraph.json       # Конфигурация LangGraph Server
├── requirements.txt     # Зависимости проекта
├── .env                 # Переменные окружения (неtracked)
└── src/
    ├── agent.py         # ReAct агент с арифметическими инструментами
    ├── main.py          # Клиент для LangGraph Server SDK
    └── settings.py      # Настройки через pydantic-settings
```

##  Возможности

### 1. Арифметический ReAct агент

Граф реализует классический ReAct паттерн:
- **assistant** — узел с LLM, который принимает решения о вызове инструментов
- **tools** — узел с инструментами (сложение, умножение, деление)
- **tools_condition** — условное ребро для маршрутизации
- **Цикл** — tools → assistant для цепочки вызовов

### 2. Интеграция с LLM

Поддержка двух провайдеров:
- **DeepSeek** (через routerai.ru) — в `main.py` и `test.ipynb`
- **OpenAI** (через proxyapi.ru) — в `src/agent.py`

### 3. LangGraph Server

Возможность запуска графа как сервиса:
- Конфигурация в `langgraph.json`
- Клиент для взаимодействия через SDK в `src/main.py`
- Поддержка тредов и потоковой передачи

##  Установка

### 1. Клонирование репозитория

```bash
git clone <repository-url>
cd Langaggraph
```

### 2. Создание виртуального окружения

```bash
python -m venv .langenv
.langenv\Scripts\activate  # Windows
source .langenv/bin/activate  # Linux/Mac
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Настройка окружения

Создайте файл `.env` в корне проекта:

```env
OPENAI_API_KEY=your_api_key_here
LANGSMITH_TRACING=true
LANGSMITH_ENDPOINT=https://api.smith.langchain.com
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_PROJECT=your_project_name
```

## 📖 Использование

### Запуск простого агента

```bash
python main.py
```

### Запуск ReAct агента

```bash
python src/agent.py
```

Пример запроса:
```
"Сложи 5 и 5. Умножь результат на 5. Раздели результат на 5"
```

### Запуск LangGraph Server

```bash
langgraph up
```

Сервер будет доступен на `http://127.0.0.1:2024`

### Клиент для сервера

```bash
python src/main.py
```

### Jupyter ноутбук

Откройте `test.ipynb` для интерактивного изучения:

```bash
jupyter notebook test.ipynb
```

##  Архитектура графа

```
START → assistant → [tool call?] → tools → assistant → ... → END
                         ↓
                       END
```

### Компоненты

| Компонент | Описание |
|-----------|----------|
| `StateGraph` | Основной класс для построения графа |
| `MessagesState` | Схема состояния с историей сообщений |
| `ToolNode` | Предузел для выполнения инструментов |
| `tools_condition` | Условная маршрутизация |
| `builder.compile()` | Компиляция графа |

##  Зависимости

Основные пакеты:
- `langgraph==1.0.5` — основная библиотека
- `langchain-core==1.2.7` — базовые компоненты LangChain
- `langchain-openai==1.1.7` — интеграция с OpenAI
- `langgraph-sdk==0.3.2` — SDK для сервера
- `pydantic-settings==2.12.0` — управление настройками

Полный список в `requirements.txt`

##  Конфигурация

### langgraph.json

```json
{
  "dependencies": ["./requirements.txt"],
  "graphs": {
    "my_agent": "./main.py:make_graph"
  },
  "env": "./.env"
}
```

Определяет:
- Зависимости для сервера
- Графы (путь к файлу:функция)
- Файл окружения

##  Примеры использования

### Одиночный вызов

```python
from langchain_core.messages import HumanMessage
from src.agent import react_graph

messages = [HumanMessage(content="Сложи 3 и 4. Умножь результат на 2.")]
result = react_graph.invoke({"messages": messages})
```

### Потоковая передача через сервер

```python
async for chunk in client.runs.stream(
    thread_id,
    'my_agent',
    input=input_messages,
    stream_mode="values",
):
    print(chunk.data['messages'][-1])
```

##  Лицензия

MIT

## 🔗 Полезные ссылки

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [LangChain Documentation](https://python.langchain.com/)
- [LangSmith](https://smith.langchain.com/)
