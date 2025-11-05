# **Network Scanner CLI by Infr4Sec**  
**Ferramenta de Varredura de Rede com Nmap + Relatórios CSV + Interface Colorida**

> **Uma CLI poderosa em Python que usa o Nmap para descobrir hosts ativos e portas abertas em uma rede, exibindo resultados em tempo real com cores e exportando tudo para CSV estruturado — ideal para auditorias de segurança, pentest e inventário de rede.**

---

## Funcionalidades

| Ícone | Recurso |
|------|--------|
| **Varredura de hosts** (ping scan) em range CIDR |
| **Scan de portas TCP** personalizáveis |
| **Detecção de serviços** (SSH, HTTP, HTTPS, etc.) |
| **Tabela colorida** no terminal com **Rich** |
| **Exportação automática** para **CSV** (Pandas) |
| **Argumentos CLI** fáceis: `--range`, `--ports`, `--output` |
| **Logs de execução** com timestamp |

---

## Estrutura do Projeto

```
network-scanner-cli/
├── scanner.py               # Script principal (CLI)
├── requirements.txt         # Dependências
├── reports/                 # ← Relatórios CSV gerados aqui
└── README.md                # ← Este arquivo
```

---

## Requisitos

| Requisito | Como Instalar |
|---------|-------------|
| **Python 3.8+** | [python.org](https://www.python.org/downloads/) |
| **Nmap** (binário) | `sudo apt install nmap` (Linux) / [nmap.org](https://nmap.org/download.html) |
| **python-nmap** | `pip install python-nmap` |
| **Pandas + Rich** | via `requirements.txt` |

---

## Instalação Rápida (3 minutos)

### 1. Baixe ou clone o projeto

```bash
git clone https://github.com/seu-usuario/network-scanner-cli.git
cd network-scanner-cli
```

> *Ou copie os arquivos manualmente.*

---

### 2. Instale o Nmap

#### Linux (Ubuntu/Debian)
```bash
sudo apt update && sudo apt install nmap -y
```

#### macOS
```bash
brew install nmap
```

#### Windows
> Baixe em: [https://nmap.org/download.html](https://nmap.org/download.html)  
> Adicione `nmap` ao **PATH** (ex: `C:\Program Files\Nmap`)

---

### 3. Instale dependências Python

```bash
pip install -r requirements.txt
```

**`requirements.txt`**
```txt
python-nmap==0.7.1
pandas==2.2.0
rich==13.7.0
```

---

## Como Usar

### Sintaxe Básica

```bash
python scanner.py --range <CIDR> --ports <portas> [--output <arquivo.csv>]
```

---

### Exemplos Práticos

#### 1. Varredura básica (rede local)

```bash
python scanner.py --range 192.168.0.0/24 --ports 22,80,443
```

#### 2. Salvar relatório

```bash
python scanner.py --range 10.0.0.0/24 --ports 22,80,443,3389 --output reports/meu_scan.csv
```

#### 3. Porta única

```bash
python scanner.py --range 192.168.1.0/24 --ports 22
```

---

## Saída no Terminal (com Rich)

```
Iniciando varredura em 192.168.0.0/24...
Portas alvo: 22, 80, 443
Hosts ativos encontrados: 12

IP              | Porta | Serviço     | Status
────────────────┼───────┼─────────────┼───────
192.168.0.1     | 22    | ssh         | Aberta
192.168.0.1     | 80    | http        | Aberta
192.168.0.10    | 80    | http        | Aberta
192.168.0.15    | 443   | https       | Fechada
192.168.0.20    | 22    | ssh         | Aberta

Relatório salvo em: reports/scan_2025-11-05_143210.csv
```

> Cores automáticas:  
> - **Verde**: Porta aberta  
> - **Vermelho**: Porta fechada  
> - **Amarelo**: Host ativo

---

## Relatório CSV Gerado

**`reports/scan_2025-11-05_143210.csv`**
```csv
IP,Porta,Serviço,Status,Timestamp
192.168.0.1,22,ssh,Aberta,2025-11-05 14:32:10
192.168.0.1,80,http,Aberta,2025-11-05 14:32:10
192.168.0.10,80,http,Aberta,2025-11-05 14:32:10
192.168.0.15,443,https,Fechada,2025-11-05 14:32:10
```

---

## Testes Recomendados

| Teste | Comando |
|------|--------|
| **Rede local** | `python scanner.py --range 192.168.0.0/24 --ports 22,80` |
| **Apenas SSH** | `python scanner.py --range 10.10.10.0/24 --ports 22` |
| **Salvar CSV** | `python scanner.py --range 172.16.0.0/24 --ports 80,443 --output relatorio.csv` |

> **Atenção:** Use apenas em redes **autorizadas**. Varredura sem permissão é ilegal.

---

## Solução de Problemas

| Problema | Solução |
|--------|--------|
| `nmap: command not found` | Instale o Nmap e adicione ao PATH |
| `Permission denied` | Execute com `sudo` (Linux) se necessário |
| `No hosts up` | Verifique firewall ou rede |
| `ImportError` | Rode `pip install -r requirements.txt` |

---

## Próximos Passos (Futuro)

- [ ] Suporte a **UDP scan**
- [ ] Exportar para **JSON + HTML**
- [ ] Modo **stealth** (`-sS`, `-sV`)
- [ ] Integração com **Slack/Discord**
- [ ] Scan recorrente com agendamento

---

## Licença

**MIT License** – Use livremente em projetos pessoais e comerciais.

---

**Pronto! Seu scanner está operacional.**

> **Comando para começar agora:**
```bash
python scanner.py --range 192.168.0.0/24 --ports 22,80,443
```

> **Projeto 3 CONCLUÍDO com sucesso!**

---

**Feito por um especialista em segurança que acredita que a melhor defesa começa com um bom scan. by infr4Sec**