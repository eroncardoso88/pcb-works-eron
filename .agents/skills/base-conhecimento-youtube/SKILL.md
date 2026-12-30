---
name: base-conhecimento-youtube
description: >-
  Gerencia a base de conhecimento auxiliar baseada em canais e vídeos do YouTube:
  extrai transcrições com timestamps, destila "skills por vídeo" focadas em
  insights e técnicas não-óbvias de reparadores experientes, e referencia vídeos
  nominalmente (nome, URL, timestamp exato e motivo) durante conversas de reparo.
---

# Skill: Base de Conhecimento YouTube (Transcrições & Skills por Vídeo)

## Princípio Central

Tanto o conhecimento da IA quanto o conhecimento do usuário podem ser **incompletos ou falhos** diante de um defeito específico. Canais especializados no YouTube frequentemente guardam macetes empíricos, medições reais, *workarounds* inteligentes e padrões de falha de lote que não estão em manuais ou esquemas.

Esta *skill* transforma vídeos em **referências acionáveis com timestamp exato**, permitindo:
1. Que a IA consulte e cite técnicas que ela mesma não saberia sem o vídeo.
2. Que o usuário assista **exatamente ao trecho relevante** do vídeo na hora de executar a ação na bancada.

---

## Estrutura de Pastas

```text
youtube-kb/
├── INDEX.md                          # Índice mestre (títulos, URLs, tags e resumo de acionamento)
├── scripts/
│   └── extrair_transcricao.py        # Script auxiliar para baixar transcrições com timestamps
└── <nome-do-canal>/
    ├── transcricoes/
    │   └── <slug-do-video>.md        # Transcrição completa com timestamps clicáveis [MM:SS]
    └── skills/
        └── <slug-do-video>.md        # Skill destilada do vídeo (insights, quando usar, timestamps-chave)
```

---

## Modo 1: Ingerir um Canal ou Vídeo

Sempre que o usuário pedir para adicionar um canal ou vídeo:

1. **Criar a pasta do canal:** `youtube-kb/<nome-do-canal>/transcricoes/` e `youtube-kb/<nome-do-canal>/skills/`.
2. **Extrair a transcrição com timestamps:**
   - Use `youtube-kb/scripts/extrair_transcricao.py` (com `youtube-transcript-api` ou `yt-dlp` em `.venv` local, instalado *on demand*).
   - Se o vídeo não tiver legenda automática nem manual no YouTube, informe o usuário (nesse caso, pode-se baixar apenas o áudio com `yt-dlp` e transcrever localmente com Whisper, ou colar manualmente).
   - Salve a transcrição limpa em `youtube-kb/<canal>/transcricoes/<slug>.md` mantendo os timestamps `[MM:SS](URL&t=XXs)`.
3. **Destilar a "Skill do Vídeo" (`skills/<slug>.md`):**
   Leia a transcrição e extraia **o que realmente agrega valor** (especialmente o que foge do óbvio), usando o template abaixo:

   ```markdown
   # Skill/Referência: <Título Exato do Vídeo>

   - **Canal:** <Nome do Canal>
   - **URL:** <URL do Vídeo>
   - **Categorias / Tags:** <ex: GPU, RTX 3060, VCore, curto 12V, jumper, MacBook>

   ## Por que esta referência é valiosa
   <Explique o insight principal, macete técnico ou abordagem inteligente que o autor usou e que não é óbvia.>

   ## Quando acionar na conversa
   <Liste sintomas, cenários de reparo, modelos de placa ou desafios em que este vídeo deve ser citado.>

   ## Momentos-Chave (Timestamps)
   - `[03:15]` (<URL>?t=195) — <Ação exata de diagnóstico ou reparo>
   - `[08:42]` (<URL>?t=522) — <Medição, valor de referência ou técnica de solda>

   ## Adaptação para a Nossa Bancada
   <Como replicar com Joyfox 30V/10A, NOYAFA, MICROLONG 1080P, Quicko T12-942, YiHUA 8858 IV — ou se aciona a regra de sugestão de compra.>
   ```

4. **Atualizar `youtube-kb/INDEX.md`:**
   Adicione uma linha na tabela mestre com: Nome do Vídeo, Canal, URL, Tags/Sintomas e Caminho da Skill.

---

## Modo 2: Consultar e Citar Durante Reparos ou Projetos

Sempre que estiver conduzindo um reparo (`diagnostico-reparo`) ou discutindo uma técnica difícil:

1. **Consulte `youtube-kb/INDEX.md`** (rápido, leve) buscando palavras-chave do equipamento, sintoma, CI ou desafio atual.
2. Se houver um vídeo promissor, leia a respectiva `skills/<slug>.md` (e, se precisar de mais detalhe, consulte o trecho exato em `transcricoes/<slug>.md`).
3. **Cite nominalmente para o usuário** seguindo este formato:
   - **Vídeo / Canal:** Nome exato do vídeo e canal
   - **Link no ponto exato:** URL com `?t=<segundos>` e o timestamp `[MM:SS]`
   - **Por que vale assistir agora:** Explique claramente qual técnica, medição ou sacada do vídeo ajuda a vencer o desafio atual da bancada.
