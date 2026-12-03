# Base no Google Drive

Drive é a fonte; `~/.cache/career-consultant` é cache do connector. Abaixo, `cache.py` significa `python3 <pasta desta skill>/scripts/cache.py`.

## Seleção de acesso

Use o connector disponível para a conta da base. Se estiver indisponível, não conectado ou o usuário preferir, aceite o caminho informado pelo usuário para uma pasta do Google Drive para computador. Se não houver caminho conhecido, peça-o; não varra pastas privadas. O caminho pode apontar para `My Drive` ou diretamente para `Career-Consultant-App`. Não copie o caminho pessoal para o repositório. Ao trocar entre connector e pasta, verifique que ambos apontam para a mesma base; não mescle bases com nomes parecidos automaticamente.

## Pasta local sincronizada

1. Resolva o caminho informado e localize `Career-Consultant-App` diretamente ou como filha. Confirme que é um diretório acessível, com `knowledge/INDEX.md`, `knowledge/estado-atual.md` e `knowledge/politica.md`. Se ausente ou ambíguo, peça esclarecimento; não crie uma base automaticamente. Não use a pasta antiga `Career-Consultant` como substituta sem escolha explícita.
2. Leia os arquivos necessários diretamente da base. Confira se o Google Drive para computador está funcionando e se os arquivos estão disponíveis; se houver erro de acesso, conflitos de sincronização ou dúvida sobre atualização, informe e não afirme que os dados estão atuais. Nunca use o cache do connector como fonte paralela.
3. Para gravação autorizada, leia novamente o arquivo atual, preserve o conteúdo não relacionado e verifique se mudou antes de gravar. Grave na pasta local, registre `knowledge/alteracoes.md` por último e leia de volta. Se houver alteração concorrente ou conflito, pare e peça decisão. Use uma sessão gravando por vez.
4. Informe que a gravação local foi feita e que a sincronização com a nuvem depende do aplicativo; só afirme sincronização concluída quando houver confirmação verificável. Não prometa histórico de versões nem apague duplicatas ou originais automaticamente.

As seções a seguir aplicam-se somente ao connector do Claude.

## Connector

Use as ferramentas do connector Google Drive (`mcp__claude_ai_Google_Drive__*`; carregue-as com ToolSearch se estiverem adiadas). Se não existirem ou pedirem login, oriente a conexão ou use a pasta local indicada pelo usuário:

1. Ativar o connector Google Drive em claude.ai, Settings, Connectors.
2. No Claude Code, rodar `/mcp` e entrar na conta.

## Abrir a base

Execute todos os passos, mesmo quando a tarefa for só de leitura.

1. `cache.py root`. Se houver ID, confirme com `get_file_metadata` que a pasta existe e não está na lixeira.
2. Sem ID válido, procure `title = 'Career-Consultant-App' and mimeType = 'application/vnd.google-apps.folder' and trashed = false`, seguindo todas as páginas. Uma pasta: grave com `cache.py root ID`. Várias: pergunte qual. Nenhuma: peça confirmação antes de criar a base.
3. Computador novo (`cache.py folder knowledge` vazio): liste as pastas filhas, desça até as subpastas necessárias e grave cada uma com `cache.py folder CAMINHO ID`. Informe a conta dona da base quando os metadados a identificarem; caso contrário, não a invente.

## Criar a base

Confirme com o usuário antes. Crie a pasta raiz e registre seu ID com `cache.py root ID`; crie as subpastas `inbox`, `knowledge`, `outputs/{analises,curriculos,curriculos/arquivo,mensagens,preparacao}`, `sources/{curriculos,feedbacks,linkedin}` e `tracking/{decisoes,entrevistas,estudos,feedbacks,processos}`. Para cada arquivo em `templates/`, copie-o para o cache no mesmo caminho relativo, envie pelo fluxo de gravação e registre com `cache.py commit`. Grave cada ID de pasta com `cache.py folder CAMINHO ID`. Não sobrescreva conteúdo local existente; em criação parcial, confira os itens existentes antes de retomar e peça decisão em caso de conflito.

## Sincronizar

1. Liste cada pasta necessária com `parentId = 'ID' and trashed = false`, sem trechos de conteúdo. Siga `nextPageToken` até acabar: as páginas podem vir pequenas.
2. `cache.py check CAMINHO ID MODIFIEDTIME ...` para os arquivos da tarefa.
3. Para cada `stale`, use `download_file_content` e registre o conteúdo com `put`, antes de ler:
   - resultado com arquivo salvo em disco: `cache.py put CAMINHO ID MODIFIEDTIME ARQUIVO`;
   - resultado com base64: `tmp=$(mktemp); echo BASE64 | base64 -d > "$tmp"; cache.py put CAMINHO ID MODIFIEDTIME "$tmp"; rm "$tmp"`.
4. Leia os arquivos no caminho dado por `cache.py path CAMINHO`. A tarefa só continua quando todo arquivo usado responde `fresh` em `check`.

Todo conteúdo passa pelo cache: `read_file_content` converte o texto e não serve de base para edição. Use-o só para espiar um documento do Google que não será gravado.

Se o Drive estiver inacessível, avise que o cache pode estar desatualizado e não grave.

Dois arquivos com o mesmo nome na mesma pasta: não escolha automaticamente. Compare as versões e peça decisão antes de usar ou descartar qualquer uma; a mais recente pode ser um envio incompleto.

## Gravar

O connector não altera o conteúdo de um arquivo existente. Cada gravação cria uma versão nova e descarta a anterior.

Um pedido para registrar ou atualizar um dado já autoriza a gravação: grave e relate. Pergunte antes apenas se houver conflito com um fato registrado ou se a base precisar ser criada.

1. Liste a pasta outra vez. Se ID ou `modifiedTime` mudaram desde a sincronização, baixe a versão nova em um arquivo à parte e aplique sua mudança sobre ela.
2. Edite a cópia no cache. Para arquivo novo, escreva-o em `cache.py path CAMINHO`.
3. `cache.py ref CAMINHO` devolve a referência `sha256:...` e o tamanho.
4. `create_file` com o mesmo `title` e `parentId`, `base64Content` igual à referência inteira (`sha256:HASH:CAMINHO_ABSOLUTO`), `contentMimeType` correto e `disableConversionToGoogleType: true`.
5. Confirme que `fileSize` da resposta é o tamanho do passo 3. Diferente ou ausente: o envio falhou. Mande a versão **nova** para a lixeira e confirme a operação; mantenha a anterior e a edição no cache, não faça `commit` e informe. Se faltar o ID novo ou a lixeira falhar, interrompa as gravações, avise sobre possível duplicata corrompida e peça resolução antes de prosseguir; nunca descarte a versão anterior.
6. Na versão anterior, se `canEdit`, use `update_file` com `description: "cc:substituido-por=ID_NOVO"`; se `canTrash`, use `trash_file`. Sem permissão (arquivo não criado pelo connector), não insista: informe o link para o usuário apagar.
7. `cache.py commit CAMINHO ID_NOVO MODIFIEDTIME`.

Grave `knowledge/alteracoes.md` por último, uma vez, cobrindo todas as mudanças da tarefa.

Versões descartadas ficam na lixeira do Drive por tempo limitado; documentos que precisam de histórico (currículos, análises) usam nomes versionados.

## Arquivar

Usado para currículos substituídos (ver `persistence.md`). Não é gravação de conteúdo:
1. Mova a versão antiga para `outputs/curriculos/arquivo/` com `update_file` e `parentId` quando `canMoveItemWithinDrive` for verdadeiro. Sem essa permissão, informe o link para o usuário mover.
2. Atualize `outputs/curriculos/INDEX.md` (grave-o como nova versão, pelo fluxo de Gravar) marcando a antiga como ARQUIVADO e a nova como VIGENTE.
3. Na pasta local sincronizada, mova o arquivo no disco e reescreva o índice pelo mesmo fluxo local.

Registre o arquivamento em `knowledge/alteracoes.md`.

## Limites

- Arquivos que o usuário coloca em `inbox/` podem ser lidos, mas não movidos nem apagados. Copie o original para `sources/` e registre o ID em `sources/INDEX.md` para não importar duas vezes.
- Não há bloqueio entre sessões: uma sessão gravando por vez.
- Nunca use `share_file` na base.
