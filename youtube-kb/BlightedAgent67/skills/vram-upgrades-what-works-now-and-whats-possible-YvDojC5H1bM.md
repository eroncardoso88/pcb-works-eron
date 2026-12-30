# Skill/Referência: VRAM Upgrades! What Works Now and What’s Possible

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=YvDojC5H1bM
- **Categorias / Tags:** GPU, VRAM upgrade, GDDR5, GDDR5X, GDDR6, GDDR6X, GDDR7, dual-rank, straps, VBIOS mod, GPU-Z, Furdur Fix, compatibilidade VRAM

## Por que esta referência é valiosa
- **Regras práticas de compatibilidade de VRAM (cruciais tanto para upgrade quanto para reparo):**
  - **Proibido misturar:** capacidades diferentes (1 GB + 2 GB), fabricantes diferentes (Samsung + Micron) ou gerações diferentes (ex.: colocar GDDR6 em placa GDDR6X fecha **curto imediato** por pinout distinto).
  - **Permitido misturar velocidades (*speed bins*):** ex.: combinar chips `HC14` e `HC16` da mesma marca/capacidade funciona (a placa opera na velocidade mais lenta). Já chips `SC` mais novos podem falhar se os *timings* não existirem na VBIOS stock.
  - **Como conferir suporte na VBIOS stock:** No **GPU-Z → Advanced → NVIDIA BIOS**, verificar a tabela *Memory Support* (em placas *dual-rank* como a RTX 3090 com 24× chips de 1 GB, cada par frente/verso aparece somado como 16-gigabit = 2 GB, já que 8 bits = 1 byte).
  - **Ferramenta indicada:** *GDDR Pinout Viewer* (do canal **Furdur Fix**) para testar linhas de memória e saber se o chip morreu ou se há defeito sob o core/trilha.
- **Mapa real por geração (o que funciona hoje vs. trava de firmware):**
  - **Capacidades existentes:** GDDR5 (512 MB / 1 GB), GDDR5X (1 GB Micron), GDDR6 (1 GB / 2 GB), GDDR6X (1 GB / 2 GB Micron), GDDR7 (2 GB / 3 GB).
  - **GTX 900:** 512 MB → 1 GB possível via *Maxwell BIOS Editor*. **GTX 10:** já usa 1 GB (sem upgrade sem PCB custom).
  - **RTX 20:** todas podem dobrar a VRAM com chips de 2 GB apenas mudando os **straps** (timings já estão na VBIOS stock; mais vantajoso na 2080 Super / 2080 Ti).
  - **RTX 30:** 3050/3060 já usam 2 GB. **3060 Ti / 3070 (GDDR6)** dobram nativamente para 16 GB (atenção a ajuste no Painel NVIDIA; testado em não-LHR, LHR pode falhar). **3080 10 GB não-LHR → 20 GB** exige transplante do core para **PCB de RTX 3090** com 20× chips de 1 GB. Já **3070 Ti, 3080 LHR, 3080 12 GB, 3080 Ti, 3090 e 3090 Ti** são travadas pela assinatura/criptografia da VBIOS (flashear BIOS de série Pro gera **Code 43** por *Device ID* incompatível).
  - **RTX 40 e RTX 50:** RTX 40 já vem no limite com chips de 2 GB (ex.: 4080 → 32 GB e 4090 → 48 GB exigem **PCB dual-rank customizado da China** + chips 2 GB GDDR6X caros, ~$50–$80/unidade). RTX 50 (GDDR7) está travada por firmware para chips de 3 GB (nativamente daria 5070→18 GB, 5070 Ti/5080→24 GB, 5090→48 GB; ou 5090→96 GB em PCB dual-rank com 32× 3 GB).
- **Fronteira de desbloqueio:** Como não dá para assinar uma VBIOS editada, projetos recentes (como o *CMP 170HX unlocker* feito com engenharia reversa assistida por IA) atuam **do lado do driver** (sendo suscetíveis a bloqueio em drivers futuros).

## Quando acionar na conversa
- Dúvida durante **reparo de VRAM** sobre poder misturar *speed bins* (`HC14` + `HC16`), marcas (Samsung vs. Micron) ou chips `SC` mais novos.
- Cliente ou projeto perguntando sobre **viabilidade técnica/financeira de upgrade de VRAM** (RTX 20/30/40/50, mod de straps ou transplante para PCB dual-rank/3090).
- Explicação de por que flashear BIOS de placa Pro (Quadro/RTX A) para liberar VRAM gera **Código 43** (*Device ID* + assinatura da VBIOS).
- Necessidade de consultar o pinout GDDR (*GDDR Pinout Viewer* do Furdur Fix) ou checar suporte de memória no GPU-Z.

## Momentos-Chave (Timestamps)
- [00:07](https://www.youtube.com/watch?v=YvDojC5H1bM&t=7s) — Capacidades disponíveis por geração: GDDR5, GDDR5X, GDDR6, GDDR6X e GDDR7.
- [00:43](https://www.youtube.com/watch?v=YvDojC5H1bM&t=43s) — Regras de ouro: proibição de misturar capacidades, fabricantes ou gerações (curto imediato) e indicação do *GDDR Pinout Viewer* (Furdur Fix).
- [01:28](https://www.youtube.com/watch?v=YvDojC5H1bM&t=88s) — Mistura de velocidades (`HC14` + `HC16` funciona na menor velocidade; alerta sobre chips `SC` sem timing na VBIOS).
- [01:51](https://www.youtube.com/watch?v=YvDojC5H1bM&t=111s) — Como consultar os chips suportados pela VBIOS stock no **GPU-Z (Advanced → NVIDIA BIOS)** e interpretação *dual-rank* (8-gigabit vs. 16-gigabit).
- [02:36](https://www.youtube.com/watch?v=YvDojC5H1bM&t=156s) — Mapa prático de upgrades: GTX 900/10, RTX 20 (straps), RTX 30 (3060 Ti/3070→16 GB, 3080 10 GB não-LHR em PCB 3090→20 GB e travas LHR/GDDR6X).
- [05:04](https://www.youtube.com/watch?v=YvDojC5H1bM&t=304s) — Série RTX 40 (PCBs dual-rank customizados da China, chips de 2 GB GDDR6X a $50–$80) e Série RTX 50 (trava de firmware para GDDR7 de 3 GB e 5090 96 GB).
- [06:59](https://www.youtube.com/watch?v=YvDojC5H1bM&t=419s) — Limitação por assinatura/criptografia da VBIOS (Code 43 em BIOS de série Pro) e *unlockers* via driver (ex.: CMP 170HX).
- [10:42](https://www.youtube.com/watch?v=YvDojC5H1bM&t=642s) — Análise de custo-benefício por modelo (3080 Ti se tivesse firmware; reservar chips caros para 4080/4090 e 5080/5090).

## Adaptação para a Nossa Bancada
- **Consulta e Compra Assertiva:** Guia imediato para evitar erro na compra de VRAM de reposição para reparos na bancada (checar tabela do **GPU-Z** no PC Windows antes de encomendar e usar o **GDDR Pinout Viewer** do Furdur Fix para medir linhas de dados/alimentação com o multímetro).
- **Mod de Straps:** A alteração de resistores de *strap* (ex.: RTX 20 / RTX 3070) é perfeitamente realizável com a **Quicko T12-942**, fluxo `AMTECH NC-559-ASM` e inspeção no **MICROLONG 1080P**.
- **Equipamentos Pendentes (Sugestão de Compra):** Qualquer upgrade completo de VRAM (troca de 8 a 24 módulos ou transplante de core para PCB *dual-rank* usando a **YiHUA 8858 IV**) exige compra prévia de **pré-aquecedor BGA** e **estênceis BGA para GDDR6/GDDR6X e GPU core**.
