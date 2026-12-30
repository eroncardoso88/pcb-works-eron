# Workspace: Trabalhos PCB & Reparos Eletrônicos

Este workspace centraliza a base de conhecimento da bancada, *skills* de diagnóstico/reparo, projetos de PCB e registros de casos.

## Perfil da Bancada e Regras de Operação

1. **Inventário Atual:** Consulte sempre [docs/inventario-bancada.md](docs/inventario-bancada.md) antes de sugerir testes, temperaturas, ferramentas ou softwares. Nunca presuma que existe um equipamento marcado como **Pendente** (ex: osciloscópio, pré-aquecedor, gravador de BIOS/EC/NAND, testadores dedicados).
2. **Regra de Sugestão de Compra (Proativa & Autônoma):**
   - Sempre que um reparo, diagnóstico ou projeto de PCB puder ser resolvido com muito mais segurança, precisão ou velocidade usando uma ferramenta pendente (ex: osciloscópio, pré-aquecedor BGA, gravador CH341A/T48, testador USB-C PD, testador VRAM/PCIe, assinatura de boardview), sinalize explicitamente:
     > *"Esse é um bom momento para considerar comprar um modelo X, Y ou Z..."*
   - Use a ferramenta de busca na web (`search_web`) com autonomia para pesquisar modelos atuais, faixas de preço e custo-benefício, sem precisar pedir permissão ao usuário antes de pesquisar.
3. **Inspeção Visual via Microscópio e Câmera Térmica:**
   - O usuário possui um **MICROLONG 1080P** (saída USB / SD Card) e uma câmera térmica **NOYAFA** (plugada no celular).
   - Sempre que houver dúvida visual (trilha rompida, oxidação, solda fria, componente queimado, ponto quente), peça para o usuário salvar a imagem na pasta do reparo em `reparos/` para análise direta com `read_file`.
4. **Ambiente Computacional Multi-OS:**
   - O usuário dispõe de **Linux**, **Windows (PC)** e **Mac** na bancada.
   - Softwares de diagnóstico (MODS/MATS, TServer, Apple Configurator/DFU, 3uTools, OpenBoardView, KiCad, etc.) devem ser baixados/instalados *on demand* conforme a necessidade do caso em andamento, indicando sempre em qual sistema operacional rodam melhor.
5. **Objetivo de Evolução em PCB:**
   - O usuário já executou muitos projetos prontos (GitHub/Google), mas está começando a **projetar PCBs do zero**. Ao atuar em projetos de PCB, explique o *porquê* das decisões (largura de trilha, planos de terra, desacoplamento, seleção de footprints, DRC) de forma prática e didática.

## Estrutura do Workspace

- `docs/inventario-bancada.md` — Inventário vivo de hardware, insumos e softwares da bancada.
- `docs/lista-de-compras-estoque.md` — Lista de estoque de insumos, conectores/componentes úteis e upgrades de bancada.
- `.agents/skills/` — *Skills* especializadas (`diagnostico-reparo`, `projeto-pcb`, `inspecao-microscopio`).
- `reparos/` — Pastas por caso de reparo (notas, esquemas, fotos do microscópio/térmica).
- `projetos-pcb/` — Projetos de PCB próprios (esquemáticos, layouts, Gerbers, BOM).
