# Alura Album - Copa do Mundo Tech

O **Alura Album** é uma aplicação web interativa e dinâmica que simula um álbum de figurinhas físico, servindo como um tributo às mentes brilhantes e tecnologias que moldaram a história da computação e do desenvolvimento de software.

## 🎯 Objetivo do Projeto

O objetivo principal deste projeto é criar uma experiência imersiva e visualmente rica de colecionar figurinhas digitais de grandes ícones da tecnologia (divididos em categorias como Inteligência Artificial, Python, Banco de Dados, Sistemas Operacionais e Celebridades Tech do cenário brasileiro). 

A aplicação foi estruturada para se conectar a uma API backend (tipicamente desenvolvida em FastAPI) que fornece dinamicamente as imagens das figurinhas. Caso o backend esteja offline, a interface apresenta os slots vazios com as descrições de cada personalidade técnica, garantindo uma degradação suave da experiência.

---

## 📂 Funcionalidades dos Arquivos Envolvidos

O projeto no diretório `frontend/` é composto por três arquivos principais, dividindo as responsabilidades de estrutura, estilo e comportamento dinâmico:

### 1. 📄 [index.html](file:///c:/Dev/cursos/alura/imersaoarquiteturawebia/i-arq-ia-alura-album-main/frontend/index.html)
Define a estrutura semântica e o esqueleto do álbum de figurinhas:
*   **Contêiner do Livro (`#book`)**: Organiza as páginas do álbum no formato de folheto interativo.
*   **Páginas Temáticas**:
    *   **Capa & Contracapa**: Páginas rígidas (`data-density="hard"`) com designs estilizados e colagens.
    *   **Página 1 (IA)**: Slots para pioneiros como Alan Turing, John McCarthy, Sam Altman, Geoffrey Hinton e Yann LeCun.
    *   **Página 2 (Python)**: Slots para Guido van Rossum, Tim Peters, Raymond Hettinger, Travis Oliphant e Wes McKinney.
    *   **Página 3 (Banco de Dados)**: Slots para Edgar F. Codd, Larry Ellison, Michael Widenius, Salvatore Sanfilippo e Eliot Horowitz.
    *   **Página 4 (Sistemas Operacionais)**: Slots para Linus Torvalds, Dennis Ritchie, Richard Stallman, Bill Gates e Steve Jobs.
    *   **Páginas 5 e 6 (Brasil)**: Slots para nomes influentes da comunidade brasileira de tecnologia e educação (como Paulo Silveira, Guilherme Silveira, Gustavo Guanabara, Rafaela Ballerini, entre outros).
*   **Componentes de Interface**:
    *   Botão de controle de áudio (`#sound-toggle`) para habilitar/desabilitar os efeitos sonoros.
    *   Setas de navegação lateral (`#btn-prev` e `#btn-next`) para virar as páginas manualmente.
*   **Dependências**: Carrega a biblioteca externa **PageFlip** via CDN para a simulação de folheamento em 3D.

### 2. 🎨 [style.css](file:///c:/Dev/cursos/alura/imersaoarquiteturawebia/i-arq-ia-alura-album-main/frontend/style.css)
Responsável por toda a identidade visual premium e efeitos modernos da interface:
*   **Paleta de Cores & Variáveis**: Utiliza tons personalizados de azul espacial (`--color-blue-universe`, `--color-deep-blue`) combinados com preto profundo e acentos vibrantes de neon.
*   **Design Responsivo e Estilização do Álbum**: Centraliza e ajusta o tamanho do álbum dinamicamente para diferentes tamanhos de tela.
*   **Efeitos Visuais**:
    *   Efeito de *glitch* animado no título da capa.
    *   Esfera tecnológica 3D brilhante com anéis orbitais no centro da capa.
    *   Destaques de neon e bordas brilhantes nos slots das figurinhas, mudando o estilo quando a figurinha é colada (`.slot-preenchido`).
*   **Micro-animações e Interatividade**: Transições suaves ao passar o mouse (hover) sobre os botões de navegação, controle de som e slots do álbum.

### 3. ⚙️ [app.js](file:///c:/Dev/cursos/alura/imersaoarquiteturawebia/i-arq-ia-alura-album-main/frontend/app.js)
Controla toda a lógica do lado do cliente, integração com API e simulação física:
*   **Consumo de API (`preencherFigurinhas`)**:
    *   Faz uma requisição assíncrona para buscar as figurinhas na rota `${API_BASE_URL}/figurinhas`.
    *   Mapeia as figurinhas e insere dinamicamente as imagens nos respectivos slots `#01` a `#30`.
    *   Trata erros de conexão caso o servidor de backend não esteja rodando.
*   **Inicialização do PageFlip**:
    *   Configura e inicializa a biblioteca `St.PageFlip` com parâmetros de dimensionamento flexível, sombras realistas e tempo de virada de página ajustado (800ms).
    *   Implementa controle de arrastar personalizado (drag/swipe) sensível a toque e mouse para evitar disparos acidentais ao interagir com links ou botões.
*   **Navegação e Atalhos**:
    *   Vincula as setas de navegação em tela para alternar as páginas.
    *   Adiciona atalhos de teclado (teclas de seta esquerda e direita) para folhear o álbum.
    *   Esconde/mostra dinamicamente as setas de navegação dependendo se o usuário está na capa ou contracapa.
*   **Síntese de Áudio (Web Audio API)**:
    *   Gera de forma sintética (via código, sem carregar arquivos de áudio externos) o efeito sonoro de papel sendo folheado (`playPaperTurnSound`).
    *   Utiliza um gerador de ruído branco associado a filtros passa-banda (`bandpass`) e passa-baixas (`lowpass`) e uma curva de varredura exponencial de frequência para simular o som realista de deslocamento do papel.
    *   Gerencia o estado de mudo (`isMuted`) sincronizado com o botão de controle na UI.

---

## 🛠️ Como Executar o Projeto

1.  **Iniciar o Backend (API)**:
    Certifique-se de que o backend está configurado e em execução na porta `8000`:
    ```bash
    cd backend/dia-3
    uvicorn main:app --reload
    ```
2.  **Abrir o Frontend**:
    Basta abrir o arquivo `index.html` em qualquer navegador web moderno ou iniciar um servidor estático local na pasta `frontend/`:
    ```bash
    # Exemplo utilizando o Live Server do VS Code ou python:
    python -m http.server 3000
    ```
    Acesse `http://localhost:3000` (ou o endereço fornecido pelo seu servidor local).
