# Conversor de Imagens 500x500

O **Conversor de Imagens 500x500** é uma ferramenta criada para padronizar e converter imagens para a resolução exata de **500 x 500 pixels**, garantindo a uniformização visual e dimensional de arquivos de forma automatizada.

## 📌 Contexto do Projeto

Durante o desenvolvimento de um projeto, surgiu a necessidade de preparar e padronizar imagens em um formato único de forma prática e repetível. Esta aplicação elimina a necessidade de ajustes manuais demorados e evita inconsistências de tamanho entre os arquivos.

## ✨ O que a aplicação faz

* **Padronização:** Redimensiona e converte imagens para 500 x 500 pixels.
* **Consistência:** Mantém a uniformidade visual e dimensional nos arquivos gerados.
* **Praticidade:** Processa múltiplos arquivos em lote de forma simples e rápida.

## 🚀 Pré-requisitos

Antes de começar, você vai precisar ter instalado em sua máquina:

* [Git](https://git-scm.com)
* [Python 3.x](https://python.org)

### Instalação de dependências:

Abra o terminal e instale a biblioteca **Pillow** (responsável pelo processamento das imagens):

```bash
pip install Pillow
```

## 💻 Como Executar e Testar

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/GabrielAugusto-source/conversor-imagens-500x500.git
   ```

2. **Acesse a pasta do projeto:**
   ```bash
   cd conversor-imagens-500x500
   ```

3. **Como usar:**
   * Crie uma pasta chamada `imagens_originais` no diretório raiz do projeto (caso ela já não exista) e coloque nela todas as imagens que deseja converter.
   * Execute o script principal:
     ```bash
     python main.py
     ```
   * O script criará automaticamente a pasta `imagens_saida` contendo todas as imagens já redimensionadas e prontas para uso.

## 📝 Observações

Projeto desenvolvido com foco prático para resolver uma demanda específica de padronização de imagens em contexto de desenvolvimento e design.
