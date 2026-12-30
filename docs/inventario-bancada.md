# Inventário da Bancada

Última atualização: 2026-12-30

## 1. Medição, Alimentação e Inspeção Visual

| Categoria | Equipamento / Modelo | Especificações & Limites Conhecidos | Status |
| :--- | :--- | :--- | :--- |
| **Multímetro** | Genérico multifunções padrão | Tensão AC/DC, resistência, continuidade, diodo (referência padrão de mercado). | Disponível |
| **Fonte de Bancada** | Joyfox Digital 30V 10A 300W | Regulável, display 4 dígitos, até 30V / 10A (300W). Excelente para injeção de tensão com limite de corrente controlado. | Disponível |
| **Câmera Térmica** | NOYAFA (smartphone) | Conecta no celular. Útil para localizar curtos, fugas de corrente e aquecimento anormal sob injeção de tensão. | Disponível |
| **Microscópio** | Mini Microscópio MICROLONG 1080P | Bom zoom; exporta imagens via USB e entrada SD Card (compatível com envio de fotos para análise pela IA). | Disponível |
| **Osciloscópio** | — | Não possui ainda. Sinalizar sempre que medição de clock, PWM, ripple, barramento I2C/SPI/USB-D+/D- ou cristal justificar compra. | **Pendente** |
| **Testadores Dedicados** | — | Sem testador USB-C PD, testador PCIe/VRAM, ShortKiller ou testadores de tela/bateria de celular. Avaliar compra sob demanda. | **Pendente** |

## 2. Solda, Retrabalho, BGA e Mecânica

| Categoria | Equipamento / Modelo | Especificações & Limites Conhecidos | Status |
| :--- | :--- | :--- | :--- |
| **Estação de Solda** | Quicko T12-942 OLED + ferro Quicko T12-907 | Aquecimento rápido (~12s), base regulável. Atualmente com **1 ponta T12**. | Disponível |
| **Estação de Ar Quente** | YiHUA 8858 IV | Soprador portátil no punho, acompanha todos os bocais originais. Boa para SMD geral; atenção à massa térmica em GPUs/placas multicamadas grandes. | Disponível |
| **Pré-aquecedor / BGA / Separadora** | — | Não possui chapa pré-aquecedora, máquina BGA ou separadora de tela. Sinalizar compra quando houver retrabalho pesado de GPU, Mac ou placa sanduíche de iPhone. | **Pendente** |
| **Mecânica e Precisão** | Kit de bancada | Suporte de PCB, pinças de precisão, bisturi/lâminas (raspagem de trilha e remoção de resina/underfill), mini retífica, mini parafusadeira para PCB. | Disponível |

## 3. Insumos de Solda e Limpeza

- **Solda:** Estanho em fio genérico (especificação exata a confirmar).
- **Fluxos:**
  - `AMTECH NC-559-ASM` (pastoso, no-clean)
  - `IMPLASTEC RMA-233` (fluxo pastoso)
- **Limpeza & Acabamento:** Álcool isopropílico, malha dessoldadora, fios de jumper esmaltados (0.01mm / 0.1mm), máscara UV + lanterna UV.

## 4. Programadores, Softwares e Computadores

- **Computadores na Bancada:** 1x **Linux**, 1x **PC Windows**, 1x **Mac**.
- **Programadores / Gravadores:** Nenhum (BIOS/SPI, EC/SIO, JCID/QianLi/i2C pendentes — seguir regra de sugestão de compra).
- **Esquemas e Boardviews:** Sem assinaturas pagas (Borneo, XZZ, ZXW, FlexBV). Softwares gratuitos (OpenBoardView, BoardViewer) e arquivos gratuitos serão baixados *on demand*.
- **Softwares de Diagnóstico:** Baixados *on demand* conforme o reparo (MODS/MATS, TServer, Apple Configurator/DFU, 3uTools, ADB/Fastboot, etc.).
- **Design de PCB:** Experiência prévia executando projetos prontos (GitHub/Google); objetivo atual é aprender e dominar projetos do zero (KiCad / EasyEDA).
