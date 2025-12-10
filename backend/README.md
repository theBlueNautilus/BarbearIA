# BarbearIA - Documentação da API

API REST para gerenciamento de barbearia desenvolvida com FastAPI e arquitetura em camadas.

## 📚 Modelos

### Usuario (Classe Base)
- `id`: int
- `nome`: string
- `email`: string
- `senha_hash`: string
- `foto_url`: string (opcional)
- `ativo`: bool

### Cliente (herda de Usuario)
- `telefone`: string

### Funcionario (herda de Usuario)
- `barbeiro`: bool
- `admin`: bool

## 🛣️ Endpoints da API

### Clientes

- `POST /api/clientes/` - Criar novo cliente
- `GET /api/clientes/` - Listar todos os clientes
- `GET /api/clientes/{id}/` - Buscar cliente por ID
- `PUT /api/clientes/{id}/` - Atualizar cliente
- `DELETE /api/clientes/{id}/` - Deletar cliente (soft delete)

### Funcionários

- `POST /api/funcionarios/` - Criar novo funcionário
- `GET /api/funcionarios/` - Listar todos os funcionários
- `GET /api/funcionarios/{id}/` - Buscar funcionário por ID
- `PUT /api/funcionarios/{id}/` - Atualizar funcionário
- `DELETE /api/funcionarios/{id}/` - Deletar funcionário (soft delete)

## 📝 Exemplos de Uso

### Criar Cliente

```bash
curl -X POST "http://localhost:8000/api/clientes/" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "João Silva",
    "email": "joao@email.com",
    "senha": "senha123",
    "telefone": "11987654321"
  }'
```

### Criar Funcionário

```bash
curl -X POST "http://localhost:8000/api/funcionarios/" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Carlos Barbeiro",
    "email": "carlos@barbearia.com",
    "senha": "senha123",
    "barbeiro": true,
    "admin": false
  }'
```

### Listar Clientes Ativos

```bash
curl "http://localhost:8000/api/clientes/?apenas_ativos=true"
```

### Atualizar Cliente

```bash
curl -X PUT "http://localhost:8000/api/clientes/1/" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "João Silva Santos",
    "telefone": "11999887766"
  }'
```

## 📖 Documentação Interativa

Após iniciar a aplicação, acesse:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
