# Persistência e governança

A mecânica de leitura e gravação está em `storage.md`.

- Fonte operacional: `knowledge/` e os registros atuais em `tracking/`. `sources/` preserva evidências originais; `inbox/` é entrada; `outputs/` guarda entregáveis derivados.
- Hierarquia: correção explícita mais recente do usuário > registro canônico confirmado > documentos anteriores > estimativa ou hipótese. Informações públicas sobre vagas têm data própria de verificação. Não use a data de importação como data do evento.
- Classifique fatos novos como FATO CONFIRMADO (fornecido ou validado pelo usuário, sem implicar verificação independente), ESTIMATIVA, HIPÓTESE ou PENDENTE. Para informação externa, use EVIDÊNCIA EXTERNA com URL e data e indique se é alegação de terceiro.
- Faça alterações pequenas, preservando o restante. Não apague registros sem autorização.
- Em `knowledge/alteracoes.md` registre data ISO, arquivo, resumo do antes e depois (sem repetir dados sensíveis), origem com o nome do computador (`hostname -s`) e status. Divergência não resolvida vai para `knowledge/pendencias.md`, com alternativas e pergunta; não substitua fato confirmado até resolver.
- Processos seletivos: um arquivo em `tracking/processos/` por combinação empresa, cargo e ID da vaga, mais a linha em `tracking/INDEX.md`. Identidade ambígua fica separada até confirmação. Oportunidade histórica não é candidatura. Cada mudança de etapa acrescenta um evento datado do que realmente ocorreu.
- Currículos: originais em `sources/curriculos/`, entregas em `outputs/curriculos/`, com nomes como `AAAA-MM-DD_empresa-cargo_pt_v01.docx`. Incremente a versão e atualize `outputs/curriculos/INDEX.md` com alvo, idioma, versão, fonte e status. Gerado, aprovado e enviado são estados diferentes.
- Só um currículo fica **VIGENTE** por idioma e alvo. Ao gerar uma versão nova, a anterior vai para `outputs/curriculos/arquivo/` e o índice a marca como ARQUIVADO, com o nome da versão que a substituiu. Currículos arquivados e originais em `sources/curriculos/` servem só como fonte de conhecimento histórico (datas, cargos, fatos confirmados): nunca use o texto deles como base de um novo currículo.
- Não deixe versões antigas soltas em `outputs/curriculos/`: ou estão vigentes, ou estão em `arquivo/`.
- Minimize dados compartilhados: buscas por cargo, stack e região não precisam de nome, e-mail, CV ou dados de recrutadores. Ao importar transcrições, guarde o que se refere à carreira do usuário, não dados de terceiros.
