# Lista de Compras: Estoque, Componentes Úteis e Upgrades

Lista organizada por prioridade para abastecer a bancada de reparos (PCs, Macs, GPUs, celulares) e projetos de PCB.

---

## 1. Estoque de Insumos de Consumo (Uso Diário)

- [ ] **Estanho em fio de qualidade conhecida:** Liga `Sn63/Pb37` (eutética, funde a 183°C) com núcleo de resina — ex: `0.5mm` ou `0.6mm` para SMD fino e `0.8mm`/`1.0mm` para conectores/terra. *(Substitui ou complementa o estanho genérico atual.)*
- [ ] **Solda em pasta (Solder Paste):**
  - [ ] `Sn42/Bi58` (138°C baixa fusão) — excelente para remover conectores plásticos, blindagens e trabalhar perto de componentes sensíveis sem derreter o entorno.
  - [ ] `Sn63/Pb37` (183°C) — padrão para reballing e soldagem SMD com ar quente.
- [ ] **Pontas T12 extras para a Quicko T12-907:** Ter apenas 1 ponta limita muito; vale estocar pelo menos 3 perfis:
  - [ ] `T12-BC2` ou `T12-C1` (chanfrada pequena — ótima para arraste/drag soldering em CIs e pads).
  - [ ] `T12-K` ou `T12-KU` (faca/k — extremamente versátil para quase tudo, inclusive limpeza de pads com malha).
  - [ ] `T12-ILS` ou `T12-J02` (curva/fina para microsolda em celular e jumpers 0.01mm).
- [ ] **Limpeza e Proteção:**
  - [ ] Cotonetes sem fiapos / escova antiestática (ESD) para limpeza com isopropílico.
  - [ ] Fita **Kapton** (poliamida resistente ao calor, ex: 10mm e 20mm) e fita alumínio para proteger conectores/plásticos do ar quente.
  - [ ] Pasta térmica de boa qualidade (para GPUs, notebooks e Macs pós-reparo) e *thermal pads* (0.5mm, 1.0mm, 1.5mm, 2.0mm).
  - [ ] Luvas ESD ou pulseira/manta antiestática (se ainda não tiver na bancada).

---

## 2. Kit de Conectores e Componentes Úteis (Estoque de Reparo & Prototipagem PCB)

Excelente custo-benefício comprar em packs pequenos (5 a 20 unidades) no AliExpress/Shopee/Mercado Livre:

- [ ] **Conectores USB para PCB:**
  - [ ] **USB-C Fêmea SMD** (6 pinos só energia + 16 pinos dados USB 2.0 + 24 pinos completo) — muito útil tanto para projetos próprios quanto para reparos.
  - [ ] **Mini USB Fêmea** (5 pinos SMD / PTH) e **Micro USB Fêmea** (kit sortido de 10–20 modelos, pois notebooks/caixinhas/controles variam muito na posição dos pinos de fixação).
- [ ] **Conectores de Alimentação e Placa:**
  - [ ] **DC Jack (P4)** sortido (modelos comuns de notebook/projetos 5.5x2.1mm e 5.5x2.5mm).
  - [ ] **Conectores JST** (XH 2.54mm e PH 2.0mm — kits com macho, fêmea e cabinhos crimpados, ótimos para projetos de PCB e reparo de coolers/baterias).
  - [ ] **Pin Headers (Barras de Pinos) 2.54mm** macho e fêmea (retos e 90°).
  - [ ] **Botões Tactile (Push Button SMD e PTH)** sortidos (para botões power/reset de placas e projetos).
- [ ] **Componentes Passivos e Proteção (Kits Book SMD):**
  - [ ] **Sample Book de Resistores SMD 0402 / 0603 / 0805** (essencial para celular = 0201/0402, PC/GPU/Mac = 0402/0603).
  - [ ] **Sample Book de Capacitores Cerâmicos MLCC 0402 / 0603 / 0805** (capacitores em curto são uma das falhas mais comuns em Mac, GPU e celular!).
  - [ ] **Diodos Schottky / TVS / Zener** sortidos (ex: SS14, SS34, B5819W, BAT54) e **Fusíveis SMD** (1A, 2A, 3A, 5A).
  - [ ] **Reguladores de Tensão** comuns para projetos PCB (AMS1117-3.3, AMS1117-5.0, conversores buck MP1584/LM2596).

---

## 3. Upgrades de Ferramentas (Prioridade Sugerida)

Não precisa comprar tudo de uma vez — seguiremos a regra de avaliar a compra conforme a demanda real dos seus reparos:

1. **Prioridade Alta (Baixo custo, alto impacto imediato):**
   - **Medidor USB-C Power Delivery (USB Tester)** (ex: FNIRSI FNB58 / Power-Z): indispensável para diagnosticar MacBooks e celulares sem abrir ou antes de desmontar (mostra negociação 5V→20V e consumo em mA).
   - **Gravador de BIOS/SPI/EEPROM básico** (ex: CH341A com adaptador 1.8V e pinça SOIC8, ou **XGecu T48** se quiser algo definitivo para BIOS/NAND/EC).
2. **Prioridade Média (Expande muito o alcance em GPU/Mac/Celular):**
   - **Pré-aquecedor (Pre-heater)** (ex: placa aquecedora controlada 200x200mm ou pré-aquecedor específico para placa de celular): evita empenamento e facilita muito solda em GPUs e placas multicamadas com a YiHUA 8858 IV.
   - **Estênceis BGA** + **Esferas de solda** (para VRAM GDDR5/GDDR6 de GPU e PMICs de celular).
   - **Assinatura de Boardview/Esquemas** (ex: Borneo Schematics ou XinZhiZao/XZZ) quando o volume de reparos de celular/Mac/GPU pagar a anuidade.
3. **Prioridade Estratégica (Diagnóstico avançado):**
   - **Osciloscópio Digital** (ex: 2 canais, 100MHz — bancada como Rigol/Siglent/Hantek ou portátil decente): para validar PWM de VRM, sinais de clock/cristal, barramento I2C/SPI e linhas de dados.
