# Skill/Referência: 22GB 2080ti Upgrade + Shunt Mod Full Video

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=Pmj3Fph1RDg
- **Categorias / Tags:** GPU, RTX 2080 Ti, VRAM Upgrade, 22GB, Straps, Shunt Mod, B0, Código 43, BGA

## Por que esta referência é valiosa
Guia completo de modificação avançada e reparo na RTX 2080 Ti (11 GB → 22 GB) somado a um *shunt mod* seguro, trazendo detalhes raros de configuração de hardware:
1. **Vulnerabilidade mecânica do chip `B0`:** Na 2080 Ti, `B0` é o chip de memória mais próximo da trava/gancho do slot PCIe — por isso é o primeiro a romper *pads* em casos de *GPU sag* ou impacto no transporte (neste caso: artefatos, Código 43 e 4 *pads* arrancados no canto superior direito de `B0`).
2. **Tabela exata de Strap Resistors (Samsung GDDR6 na 2080 Ti):**
   - **Samsung 1 GB (11 GB total):** `000` (Strap 2 = 0, Strap 1 = 0, Strap 0 = 0).
   - **Samsung 2 GB (22 GB total):** `110` (Strap 2 = 1, Strap 1 = 1, Strap 0 = 0).
   - Sem ajustar os *straps*, a placa não reconhece os 22 GB e os drivers não carregam; se ajustados incorretamente, a GPU pode nem dar POST.
3. **Prática segura em BGA múltiplo (11 chips):** Só puxar o chip após um leve toque lateral confirmar que toda a solda derreteu; nivelar os 11 *footprints* com solda *leaded* + malha; validar com toque elástico (*bounce back*) na soldagem; medir **1.8V** e **memória (FBVDDQ)** sem curto antes de energizar; fazer teste rápido com dissipador provisório (MATS + Unigine Heaven) antes da montagem final.
4. **Engenharia do Shunt Mod sem fritar o slot PCIe:**
   - Empilhar um resistor de `5 mΩ` em paralelo sobre o shunt original de `5 mΩ` cai a resistência equivalente para `2.5 mΩ`, dobrando a potência real em relação ao que o CI monitor lê (ex.: 60 W reportados no GPU-Z/HWiNFO = 120 W reais).
   - **Regra vital:** Fazer o *shunt mod* **apenas nos resistores shunt dos conectores 12V PCIe 8-pin**, **nunca** no shunt do slot PCIe da placa-mãe, evitando sobrecarregar as trilhas do slot.
   - A 2080 Ti mostrada tem 14 fases de core × 60 A (capacidade teórica de 840 W), mudando o limitador no GPU-Z de *Power* para *Voltage* (PerfCap azul). Recomenda travar a tensão (*voltage lock*) para evitar consumo desnecessário e apertar o cooler ao redor do core em padrão **X**.

## Quando acionar na conversa
- RTX 2080 Ti com **Código 43**, artefatos e erro no canal **`B0`** (investigar *pads* arrancados próximo à trava PCIe).
- Projetos de **upgrade de VRAM** (2080 Ti 11 GB → 22 GB, ou referências de configuração de *strap resistors* em GPUs NVIDIA).
- Dúvidas sobre como executar um **Shunt Mod** de forma segura (quais shunts modificar e cálculo de resistência em paralelo `5 mΩ // 5 mΩ = 2.5 mΩ`).

## Momentos-Chave (Timestamps)
- `[00:14](https://www.youtube.com/watch?v=Pmj3Fph1RDg&t=14s)` — Diagnóstico inicial: erro em `B0`, Código 43 e explicação de que `B0` sofre primeiro com *GPU sag*/impacto por ficar junto à trava PCIe.
- `[00:59](https://www.youtube.com/watch?v=Pmj3Fph1RDg&t=59s)` — Remoção dos 11 chips com pré-aquecedor + ar quente (só puxar após confirmar fusão pelo toque) e preparo dos pads com solda *leaded* + malha.
- `[02:13](https://www.youtube.com/watch?v=Pmj3Fph1RDg&t=133s)` — Fluxo Omega 559 (limpeza com álcool isopropílico + ar comprimido sem cuba ultrassônica), posicionamento e checagem *bounce back*.
- `[03:15](https://www.youtube.com/watch?v=Pmj3Fph1RDg&t=195s)` — Medição de 1.8V e memória antes de ligar; visualização dos 4 *pads* rompidos no chip `B0` antigo (`[03:29](https://www.youtube.com/watch?v=Pmj3Fph1RDg&t=209s)`).
- `[03:37](https://www.youtube.com/watch?v=Pmj3Fph1RDg&t=217s)` — Teste de memória rápido com dissipador provisório antes de mexer nos *straps*.
- `[03:57](https://www.youtube.com/watch?v=Pmj3Fph1RDg&t=237s)` — **Configuração dos Strap Resistors:** Samsung 1 GB (`000`) → Samsung 2 GB (`110`), impacto no POST e carregamento de driver.
- `[04:33](https://www.youtube.com/watch?v=Pmj3Fph1RDg&t=273s)` — Validação no Windows + Unigine Heaven confirmando 22 GB reconhecidos e core saudável.
- `[05:08](https://www.youtube.com/watch?v=Pmj3Fph1RDg&t=308s)` — **Shunt Mod:** `5 mΩ` em paralelo com `5 mΩ` = `2.5 mΩ` somente nos conectores PCIe 8-pin (preservando o slot da placa-mãe); trava de tensão e aperto em padrão X (`[06:38](https://www.youtube.com/watch?v=Pmj3Fph1RDg&t=398s)`).

## Adaptação para a Nossa Bancada
- **Medição, microsolda e inspeção (compatível):** **MICROLONG 1080P** para alinhar os 11 BGAs, inspecionar *pads* de `B0` e soldar os minúsculos resistores de *strap* (0402/0201) e empilhar os resistores shunt `5 mΩ` usando **Quicko T12-942**; multímetro padrão para checar 1.8V e FBVDDQ antes de energizar; **PC Windows/Linux** para MATS/MODS, GPU-Z e Heaven.
- **Limitação crítica — Pré-aquecedor (PENDENTE):** Trocar 11 chips GDDR6 numa placa grande como a RTX 2080 Ti **exige chapa pré-aquecedora** — tentar fazer apenas com a **YiHUA 8858 IV** aumenta muito o risco de delaminação, empenamento de PCB e novos *pads* rompidos.
