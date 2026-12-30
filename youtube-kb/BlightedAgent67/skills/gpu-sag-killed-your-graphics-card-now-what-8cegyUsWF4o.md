# Skill/Referência: GPU Sag Killed Your Graphics Card. Now What?

- **Canal:** BlightedAgent67
- **URL:** https://www.youtube.com/watch?v=8cegyUsWF4o
- **Categorias / Tags:** GPU, RTX 3080, EVGA, GPU Sag, MATS/MODS, Reballing BGA, Pad Repair, VRAM, F0, A1

## Por que esta referência é valiosa
Mostra o comportamento clássico de danos mecânicos por *GPU sag* (empenamento pelo peso do dissipador) em placas RTX 3080:
1. **Interpretação exata do relatório do MODS:** Erro com máscara `2` no canal F indica `F0` (segundo chip do canal F); máscara `8` indicaria `F1` (primeiro chip). Canais A–E com `0` confirmam ausência de erros nesses bancos.
2. **Correlação entre posição do chip de memória e falha sob o Core:** Erros nos chips das extremidades/próximos ao slot PCIe (`F0`, `A1` ou `A0`) raramente são defeito interno do CI de memória — quase sempre são soldas *lead-free* trincadas ou *pads* arrancados sob o **core** ou sob esses chips. Em erros de `F0`, é praticamente obrigatório fazer *reballing* do core também; em `A1`, às vezes só o reballing da memória resolve temporariamente, mas tende a voltar a falhar sob o core.
3. **Por que não fazer apenas reflow:** Sem remover os chips, não se vê *pads* arrancados (neste caso havia 6 *pads* comprometidos sob os chips). Testar cada *pad* suspeito empurrando levemente (*nudging*) garante que *pads* prestes a soltar sejam reconstruídos antes da remontagem.
4. **Dica térmica EVGA:** A EVGA RTX 3080 12 GB veio sem *thermal pads* entre a traseira do PCB e o *backplate*; reutilizar os pads antigos dobrados ao meio melhora a dissipação em vez de aprisionar calor atrás da placa.
5. **Alternativa de último caso:** Menciona existência de BIOS modificadas (origem russa/chinesa, séries RTX 30/40/50) para desabilitar um canal de memória caso uma linha de dados/sinal esteja morta no lado do core.

## Quando acionar na conversa
- Placas RTX 3080 / 3080 Ti / 3090 (especialmente EVGA ou placas pesadas sem suporte) com sintoma de sem vídeo / sem POST / travada no LED VGA.
- Resultados do MATS/MODS apontando falhas isoladas em `F0`, `A1` ou `A0`.
- Dúvida entre fazer *reflow* simples vs. *reballing* completo com inspeção e reconstrução de *pads* BGA.
- Casos em que o usuário pergunta como limpar fluxo debaixo do core sem cuba ultrassônica (álcool isopropílico 99% + ar comprimido + cotonete nos cantos para drenar por capilaridade).

## Momentos-Chave (Timestamps)
- `[00:00](https://www.youtube.com/watch?v=8cegyUsWF4o&t=0s)` — Lacre de fábrica intacto aumenta muito a chance de reparo bem-sucedido (sem danos prévios de terceiros); sintoma de sem vídeo / LED VGA aceso.
- `[00:44](https://www.youtube.com/watch?v=8cegyUsWF4o&t=44s)` — Medição inicial de fusíveis (12V e 5V OK) antes de ligar em testes.
- `[00:52](https://www.youtube.com/watch?v=8cegyUsWF4o&t=52s)` — Diagnóstico no MODS com a GPU como secundária: leitura do erro `2` no canal F (`F0`) vs `8` (`F1`).
- `[01:32](https://www.youtube.com/watch?v=8cegyUsWF4o&t=92s)` — Remoção de `F0` e preventiva de `A1` com pré-aquecedor + ar quente devido à solda *lead-free* trincada por *GPU sag*.
- `[02:12](https://www.youtube.com/watch?v=8cegyUsWF4o&t=132s)` — Remoção do core, mistura de solda com chumbo (*leaded*) e uso de malha dessoldadora para planificar *pads*.
- `[02:52](https://www.youtube.com/watch?v=8cegyUsWF4o&t=172s)` — Raspagem de *pad* oxidado com pinça para aceitar solda nova e aplicação das esferas com baixa temperatura/baixo fluxo de ar.
- `[03:20](https://www.youtube.com/watch?v=8cegyUsWF4o&t=200s)` — Teste mecânico (*nudging*) dos *pads* no PCB e reconstrução de 3+3 *pads* arrancados raspando máscara e soldando novos *pads* + máscara UV.
- `[04:20](https://www.youtube.com/watch?v=8cegyUsWF4o&t=260s)` — Regra técnica: erros em `F0` ou `A1` exigem atenção ao core; menção a BIOS que desabilitam canais de memória.
- `[06:05](https://www.youtube.com/watch?v=8cegyUsWF4o&t=365s)` — Proteção de capacitores eletrolíticos, soldagem das memórias e do core com teste de toque (*bounce back*) e limpeza final do fluxo sob o core (`[07:17](https://www.youtube.com/watch?v=8cegyUsWF4o&t=437s)`).
- `[07:02](https://www.youtube.com/watch?v=8cegyUsWF4o&t=422s)` — Medições obrigatórias pós-reballing antes de energizar: 1.8V, memória (FBVDDQ) e PEX sem curto.
- `[07:33](https://www.youtube.com/watch?v=8cegyUsWF4o&t=453s)` — Macete térmico no *backplate* da EVGA reutilizando pads dobrados ao meio.

## Adaptação para a Nossa Bancada
- **Diagnóstico inicial (100% compatível):** Usar o multímetro padrão para checar fusíveis, 12V, 5V, 1.8V, FBVDDQ e PEX, e rodar **MODS/MATS** no **PC Windows/Linux** (com a GPU como secundária via vídeo integrado ou segunda GPU).
- **Inspeção e reconstrução de pads (compatível):** O microscópio **MICROLONG 1080P** permite inspecionar trincas e *pads* arrancados; a estação **Quicko T12-942** + bisturi + fio/pads de reposição + **máscara UV e lanterna UV** (já no estoque) executam perfeitamente o reparo dos *pads*.
- **Limitação crítica — Pré-aquecedor e Estêncil (PENDENTE):** A **YiHUA 8858 IV** sozinha não consegue aquecer uniformemente um PCB espesso de RTX 3080 para sacar o core BGA sem risco de empenar ou arrancar *pads*. **Este reparo exige compra de chapa pré-aquecedora/BGA e estêncil BGA específico do core/GDDR6X** antes de tentar o *reballing*.
