# exercicios.py
# Banco de questões (gabarito e comentários por alternativa). Fica só no servidor;
# as respostas dos participantes são gravadas no Firestore (coleção "exercicios").

EXERCICIOS = {'introducao': [{'id': 'q1',
                 'categoria': 'CESGRANRIO - 2024',
                 'enunciado': 'Um dos desafios enfrentados pelas organizações no século XXI é a crescente '
                              'complexidade dos problemas que lhes são apresentados. Uma opção para que as '
                              'organizações possam ser eficientes e eficazes é a utilização do pensamento '
                              'computacional, por suas características peculiares. O pensamento '
                              'computacional caracteriza-se pela(o)',
                 'opcoes': [{'letra': 'A',
                             'texto': 'Pensamento recursivo, pelo pensamento orientado à mitigação de '
                                      'problemas e pelo uso do raciocínio heurístico na busca de uma '
                                      'solução.',
                             'correta': True,
                             'racional': 'Correto! O PC é uma forma de pensar, que utiliza o raciocínio '
                                         'recursivo e heurístico na resolução de problemas complexos, e não '
                                         'se limita a linguagens de programação ou a passos mecânicos.'},
                            {'letra': 'B',
                             'texto': 'Conceitualização, ou seja, por adotar as especificações utilizadas na '
                                      'codificação de um programa de computador, com base em apenas um nível '
                                      'de abstração, para a resolução do problema apresentado.',
                             'correta': False,
                             'racional': 'Essa alternativa reduz ou distorce o conceito; o PC é mais amplo e '
                                         'abrange habilidades aplicáveis além da programação, além de usar '
                                         'múltiplos níveis de abstração.'},
                            {'letra': 'C',
                             'texto': 'Habilidade para seguir, de forma mecanizada, as especificações '
                                      'explicitadas nas rotas e nos protocolos de solução para o problema '
                                      'apresentado.',
                             'correta': False,
                             'racional': 'O PC é um conjunto de habilidades de pensamento e não se resume à '
                                         'capacidade de seguir instruções de forma mecanizada.'},
                            {'letra': 'D',
                             'texto': 'Isolamento das questões referentes ao problema apresentado e '
                                      'tratamento puramente matemático dessas questões.',
                             'correta': False,
                             'racional': 'O PC é mais amplo do que o tratamento puramente matemático e é '
                                         'aplicado em diversos contextos, não apenas em questões isoladas.'},
                            {'letra': 'E',
                             'texto': 'Promoção, no ser humano, de um modo de pensamento similar ao de '
                                      'computadores, pela utilização da forma binária de tratamento de dados '
                                      'na resolução do problema apresentado.',
                             'correta': False,
                             'racional': 'O PC é uma forma de pensar, e não envolve diretamente a utilização '
                                         'da forma binária de tratamento de dados pelo ser humano.'}]},
                {'id': 'q2',
                 'categoria': 'IADES - 2022',
                 'enunciado': 'Segundo o texto, Wing destacou algumas ferramentas com o objetivo de resolver '
                              'problemas de forma eficiente e criativa. Assinale a alternativa que '
                              'corresponde a algumas dessas ferramentas mentais.',
                 'opcoes': [{'letra': 'A',
                             'texto': 'Conhecimento algébrico e estatístico',
                             'correta': False,
                             'racional': 'Embora úteis, estas são habilidades acadêmicas, não as ferramentas '
                                         'mentais centrais do Pensamento Computacional.'},
                            {'letra': 'B',
                             'texto': 'Reformulação do problema e abstração',
                             'correta': True,
                             'racional': 'Correto! A Reformulação do problema (Decomposição) e a Abstração '
                                         'são ferramentas mentais centrais do PC, destacadas por Wing.'},
                            {'letra': 'C',
                             'texto': 'Depuração e habilidade com compiladores',
                             'correta': False,
                             'racional': 'Estas são habilidades de desenvolvimento de software '
                                         '(codificação), não as ferramentas conceituais de pensamento.'},
                            {'letra': 'D',
                             'texto': 'Habilidade com programação e pensamento matemático',
                             'correta': False,
                             'racional': 'O PC abrange o pensamento matemático, mas é mais focado em '
                                         'decomposição, padrões e abstração.'},
                            {'letra': 'E',
                             'texto': 'Decomposição e topologia',
                             'correta': False,
                             'racional': 'Topologia não é uma ferramenta central do Pensamento '
                                         'Computacional; os pilares são Decomposição, Reconhecimento de '
                                         'Padrões, Abstração e Algoritmos.'}]},
                {'id': 'q3',
                 'categoria': 'Wing (2006)',
                 'enunciado': 'Na perspectiva de Wing (2006), o Pensamento Computacional se distingue '
                              'porque:',
                 'opcoes': [{'letra': 'A',
                             'texto': 'Envolve apenas abstração e algoritmos.',
                             'correta': False,
                             'racional': 'O PC envolve outros pilares como decomposição e reconhecimento de '
                                         'padrões, além de abstração e algoritmos.'},
                            {'letra': 'B',
                             'texto': 'Substitui o raciocínio humano por processos automatizados.',
                             'correta': False,
                             'racional': 'O PC potencializa o raciocínio humano, não o substitui por '
                                         'processos automatizados.'},
                            {'letra': 'C',
                             'texto': 'Transfere para o cotidiano o modo de pensar usado na computação.',
                             'correta': True,
                             'racional': 'Perfeito! Wing descreve o Pensamento Computacional como uma '
                                         'maneira de aplicar princípios da computação em qualquer domínio da '
                                         'vida e do ensino.'},
                            {'letra': 'D',
                             'texto': 'Limita-se à decomposição de problemas.',
                             'correta': False,
                             'racional': 'A decomposição é apenas um dos pilares; o PC é mais amplo e '
                                         'integra outros conceitos.'},
                            {'letra': 'E',
                             'texto': 'Prioriza a automação de tarefas.',
                             'correta': False,
                             'racional': 'A automação é um resultado do PC, mas não é a característica que o '
                                         'define como modo de pensamento.'}]},
                {'id': 'q4',
                 'categoria': 'Pedagógico',
                 'enunciado': 'A aplicação do Pensamento Computacional na educação contribui para:',
                 'opcoes': [{'letra': 'A',
                             'texto': 'Reduzir a necessidade de pensamento crítico.',
                             'correta': False,
                             'racional': 'O PC estimula e depende do pensamento crítico para formulação de '
                                         'soluções.'},
                            {'letra': 'B',
                             'texto': 'Estimular memorização e repetição de conteúdos.',
                             'correta': False,
                             'racional': 'O foco do PC é a compreensão do processo e a aplicação criativa, '
                                         'não a memorização.'},
                            {'letra': 'C',
                             'texto': 'Desenvolver autonomia intelectual e resolução criativa de problemas.',
                             'correta': True,
                             'racional': 'Exatamente! O PC favorece a autonomia, o protagonismo na '
                                         'aprendizagem e o desenvolvimento de soluções criativas para '
                                         'problemas de qualquer área.'},
                            {'letra': 'D',
                             'texto': 'Substituir o professor por ferramentas digitais.',
                             'correta': False,
                             'racional': 'O PC é uma metodologia que complementa o papel do professor, '
                                         'focando no "como" pensar, e não em ferramentas de substituição.'},
                            {'letra': 'E',
                             'texto': 'Ensinar apenas conceitos tecnológicos.',
                             'correta': False,
                             'racional': 'O PC é um conceito transversal aplicável a todas as áreas do '
                                         'conhecimento.'}]},
                {'id': 'q5',
                 'categoria': 'Pedagógico',
                 'enunciado': 'Na formação docente, o Pensamento Computacional deve ser entendido como:',
                 'opcoes': [{'letra': 'A',
                             'texto': 'Um conteúdo isolado da prática pedagógica.',
                             'correta': False,
                             'racional': 'O PC deve ser integrado e aplicado em diversas práticas e áreas do '
                                         'ensino, não sendo um conteúdo isolado.'},
                            {'letra': 'B',
                             'texto': 'Um recurso complementar sem relevância.',
                             'correta': False,
                             'racional': 'O PC é fundamental e possui grande relevância como abordagem '
                                         'pedagógica.'},
                            {'letra': 'C',
                             'texto': 'Um eixo metodológico para promover raciocínio lógico e resolução '
                                      'criativa.',
                             'correta': True,
                             'racional': 'Exato! Ele atua como base para o ensino ativo e investigativo, '
                                         'estruturando o raciocínio lógico e estimulando a criatividade.'},
                            {'letra': 'D',
                             'texto': 'Uma ferramenta para substituir o planejamento didático.',
                             'correta': False,
                             'racional': 'O PC aprimora e serve de base para o planejamento didático, mas '
                                         'não o substitui.'},
                            {'letra': 'E',
                             'texto': 'Um conceito voltado apenas à robótica.',
                             'correta': False,
                             'racional': 'O PC é uma abordagem pedagógica que apoia todas as áreas, indo '
                                         'muito além da robótica.'}]}],
 'decomposicao': [{'id': 'q1',
                   'categoria': 'Conceitual',
                   'enunciado': 'A decomposição é válida no âmbito educacional porque permite:',
                   'opcoes': [{'letra': 'A',
                               'texto': 'Tratar partes de um problema isoladamente, sem relação entre si.',
                               'correta': False,
                               'racional': 'A decomposição mantém as relações entre as partes para que a '
                                           'solução final seja coerente.'},
                              {'letra': 'B',
                               'texto': 'Entender o todo a partir da análise de suas partes interconectadas.',
                               'correta': True,
                               'racional': 'Excelente! Decompor é compreender a estrutura de um sistema '
                                           'complexo a partir da análise das suas partes interconectadas, '
                                           'tornando o problema gerenciável.'},
                              {'letra': 'C',
                               'texto': 'Reduzir a complexidade eliminando etapas críticas.',
                               'correta': False,
                               'racional': 'O objetivo é simplificar, mas mantendo todas as etapas '
                                           'críticas.'},
                              {'letra': 'D',
                               'texto': 'Resolver problemas sem planejamento prévio.',
                               'correta': False,
                               'racional': 'A decomposição é, fundamentalmente, uma ferramenta de '
                                           'planejamento.'},
                              {'letra': 'E',
                               'texto': 'Repetir processos automáticos sem reflexão.',
                               'correta': False,
                               'racional': 'O PC exige reflexão constante sobre o processo.'}]},
                  {'id': 'q2',
                   'categoria': 'Aplicação Pedagógica',
                   'enunciado': 'Em contextos educacionais, decompor um problema significa:',
                   'opcoes': [{'letra': 'A',
                               'texto': 'Reduzir o conteúdo a tópicos de memorização.',
                               'correta': False,
                               'racional': 'A decomposição é o oposto da memorização, pois foca na '
                                           'compreensão estrutural do conteúdo.'},
                              {'letra': 'B',
                               'texto': 'Planejar etapas didáticas coerentes e complementares.',
                               'correta': True,
                               'racional': 'Correto! Decomposição, no ensino, transforma grandes objetivos '
                                           'em pequenas etapas de aprendizagem sequenciais e interligadas.'},
                              {'letra': 'C',
                               'texto': 'Fragmentar o conhecimento sem conexão.',
                               'correta': False,
                               'racional': 'O foco é na conexão, e não na fragmentação do conhecimento.'},
                              {'letra': 'D',
                               'texto': 'Aplicar fórmulas matemáticas a problemas sociais.',
                               'correta': False,
                               'racional': 'A decomposição é uma habilidade de raciocínio, não um método de '
                                           'cálculo.'},
                              {'letra': 'E',
                               'texto': 'Focar apenas no produto final.',
                               'correta': False,
                               'racional': 'A decomposição exige que se foque tanto no processo quanto no '
                                           'produto final.'}]},
                  {'id': 'q3',
                   'categoria': 'Desafios',
                   'enunciado': 'Um desafio da decomposição é:',
                   'opcoes': [{'letra': 'A',
                               'texto': 'Não permitir revisão dos subproblemas.',
                               'correta': False,
                               'racional': 'A decomposição deve ser revisada e ajustada conforme o andamento '
                                           'do processo.'},
                              {'letra': 'B',
                               'texto': 'Requerer análise constante das relações entre partes.',
                               'correta': True,
                               'racional': 'Perfeito! O maior desafio é garantir que as relações entre as '
                                           'partes funcionem corretamente para alcançar o objetivo geral.'},
                              {'letra': 'C',
                               'texto': 'Impedir o trabalho colaborativo.',
                               'correta': False,
                               'racional': 'Pelo contrário, ela facilita o trabalho colaborativo ao atribuir '
                                           'subtarefas.'},
                              {'letra': 'D',
                               'texto': 'Eliminar as interdependências.',
                               'correta': False,
                               'racional': 'A decomposição busca entender as interdependências para garantir '
                                           'a solução final.'},
                              {'letra': 'E',
                               'texto': 'Ser aplicável apenas em contextos tecnológicos.',
                               'correta': False,
                               'racional': 'É aplicável a todos os contextos da vida e do ensino.'}]},
                  {'id': 'q4',
                   'categoria': 'Falha na Aplicação',
                   'enunciado': 'Quando a decomposição falha, o problema costuma estar em:',
                   'opcoes': [{'letra': 'A',
                               'texto': 'Excesso de colaboração.',
                               'correta': False,
                               'racional': 'O trabalho em equipe costuma ser positivo para a decomposição.'},
                              {'letra': 'B',
                               'texto': 'Falta de clareza na definição dos subproblemas.',
                               'correta': True,
                               'racional': 'Exato! A falta de clareza nas partes (subproblemas) impede que o '
                                           'processo de montagem final funcione.'},
                              {'letra': 'C',
                               'texto': 'Divisão excessiva do conteúdo.',
                               'correta': False,
                               'racional': 'A divisão é necessária; o problema é a fragmentação sem '
                                           'propósito.'},
                              {'letra': 'D',
                               'texto': 'Número elevado de revisões.',
                               'correta': False,
                               'racional': 'Revisões são benéficas.'},
                              {'letra': 'E',
                               'texto': 'Falta de recursos tecnológicos.',
                               'correta': False,
                               'racional': 'A decomposição é um processo mental, não dependente de '
                                           'tecnologia.'}]},
                  {'id': 'q5',
                   'categoria': 'Metodologia',
                   'enunciado': 'Em um planejamento didático, a decomposição pode auxiliar na:',
                   'opcoes': [{'letra': 'A',
                               'texto': 'Fragmentação do conhecimento.',
                               'correta': False,
                               'racional': 'O termo "fragmentação" sugere divisão sem sentido; a '
                                           'decomposição busca conexões.'},
                              {'letra': 'B',
                               'texto': 'Organização de sequências didáticas coerentes.',
                               'correta': True,
                               'racional': 'Exato! A decomposição é a base para criar um fluxo de ensino '
                                           'progressivo e interligado, ou seja, sequências didáticas '
                                           'coerentes.'},
                              {'letra': 'C',
                               'texto': 'Eliminação de conteúdos secundários.',
                               'correta': False,
                               'racional': 'O foco é em como resolver o problema, e não em eliminar etapas.'},
                              {'letra': 'D',
                               'texto': 'Exclusão de etapas avaliativas.',
                               'correta': False,
                               'racional': 'As etapas avaliativas são subproblemas importantes que precisam '
                                           'ser decompostos.'},
                              {'letra': 'E',
                               'texto': 'Redução da autonomia discente.',
                               'correta': False,
                               'racional': 'O objetivo é dar ao aluno autonomia sobre as partes do '
                                           'processo.'}]}],
 'rec-padrao': [{'id': 'q1',
                 'categoria': 'Conceitual',
                 'enunciado': 'Por que a identificação de padrões é crucial após a decomposição de um '
                              'problema?',
                 'opcoes': [{'letra': 'A',
                             'texto': 'Para re-dividir o problema em etapas ainda menores.',
                             'correta': False,
                             'racional': 'A decomposição já quebrou o problema; o padrão serve para '
                                         'encontrar similaridades, não para re-dividir.'},
                            {'letra': 'B',
                             'texto': 'Para criar soluções genéricas que podem ser aplicadas a várias '
                                      'subtarefas semelhantes.',
                             'correta': True,
                             'racional': 'Correto! Padrões permitem a criação de uma solução única e '
                                         'genérica (abstração) que pode ser aplicada a todas as subtarefas '
                                         'semelhantes.'},
                            {'letra': 'C',
                             'texto': 'Para garantir que o problema não tenha detalhes irrelevantes.',
                             'correta': False,
                             'racional': 'A identificação de padrões pode simplificar, mas o objetivo '
                                         'primário é a otimização da solução.'},
                            {'letra': 'D',
                             'texto': 'Para gerar o algoritmo final sem precisar de mais etapas.',
                             'correta': False,
                             'racional': 'Algoritmos é o próximo passo. O padrão é a ponte entre a '
                                         'decomposição e a abstração/algoritmo.'}]},
                {'id': 'q2',
                 'categoria': 'Aplicação Pedagógica',
                 'enunciado': 'Em um conjunto de provas de matemática, 80% dos alunos cometeram erros na '
                              'mesma fórmula. Qual ação demonstra o reconhecimento e uso de um padrão?',
                 'opcoes': [{'letra': 'A',
                             'texto': 'Criar 10 provas diferentes para evitar que os alunos copiem as '
                                      'respostas.',
                             'correta': False,
                             'racional': 'Isso é Decomposição, não reconhecimento de padrões. O padrão já '
                                         'está estabelecido (erro na fórmula).'},
                            {'letra': 'B',
                             'texto': 'Devolver as provas e pedir que cada aluno revise seus próprios erros.',
                             'correta': False,
                             'racional': 'Essa é uma resposta individualizada, não uma otimização sistêmica '
                                         'baseada no padrão do erro.'},
                            {'letra': 'C',
                             'texto': 'Explicar aos alunos o conceito fundamental por trás da fórmula, '
                                      'ignorando a parte prática.',
                             'correta': False,
                             'racional': 'A abstração viria após identificar o erro recorrente, focando no '
                                         'princípio por trás da fórmula, mas a ação ainda não demonstra o '
                                         'uso do padrão.'},
                            {'letra': 'D',
                             'texto': 'Interromper a próxima aula para fazer uma revisão coletiva focada '
                                      'apenas na aplicação correta daquela fórmula.',
                             'correta': True,
                             'racional': 'Correto! Ao notar que o erro é comum, o professor aplica uma '
                                         'solução centralizada (revisão da fórmula) que aborda o ponto fraco '
                                         'de forma eficiente.'}]},
                {'id': 'q3',
                 'categoria': 'Desenvolvimento de Habilidade',
                 'enunciado': 'A repetição intencional de um mesmo tipo de exercício (com dados diferentes) '
                              'para que o aluno internalize uma regra ou método é uma aplicação didática '
                              'direta de qual pilar do Pensamento Computacional?',
                 'opcoes': [{'letra': 'A',
                             'texto': 'Abstração.',
                             'correta': False,
                             'racional': 'Abstração é a simplificação; a repetição é a prática de encontrar '
                                         'e aplicar a regra.'},
                            {'letra': 'B',
                             'texto': 'Reconhecimento de Padrões.',
                             'correta': True,
                             'racional': 'Exato! O aluno pratica o reconhecimento de que, apesar dos números '
                                         'diferentes, o método (o padrão) para a solução é sempre o mesmo.'},
                            {'letra': 'C',
                             'texto': 'Decomposição.',
                             'correta': False,
                             'racional': 'Decomposição é a quebra do problema; aqui, a ênfase é na solução '
                                         'recorrente.'},
                            {'letra': 'D',
                             'texto': 'Algoritmos.',
                             'correta': False,
                             'racional': 'Algoritmos é a sequência de passos; o Reconhecimento de Padrões é '
                                         'que define qual sequência usar.'}]},
                {'id': 'q4',
                 'categoria': 'Relação entre Pilares',
                 'enunciado': 'Qual é o pilar do Pensamento Computacional que, obrigatoriamente, precede o '
                              'reconhecimento de padrões?',
                 'opcoes': [{'letra': 'A',
                             'texto': 'Abstração.',
                             'correta': False,
                             'racional': 'A Abstração vem após o reconhecimento do padrão (para simplificar '
                                         'o método), mas a Decomposição vem antes.'},
                            {'letra': 'B',
                             'texto': 'Algoritmos.',
                             'correta': False,
                             'racional': 'Algoritmos é o resultado final. O padrão é que permite a criação '
                                         'de um algoritmo.'},
                            {'letra': 'C',
                             'texto': 'Decomposição.',
                             'correta': True,
                             'racional': 'Correto! É preciso decompor o problema em partes para que se '
                                         'possa, então, comparar essas partes e identificar padrões '
                                         '(semelhanças).'},
                            {'letra': 'D',
                             'texto': 'Depuração (Debugging).',
                             'correta': False,
                             'racional': 'Depuração é um processo de correção que pode ocorrer em qualquer '
                                         'fase.'}]},
                {'id': 'q5',
                 'categoria': 'Benefício Principal',
                 'enunciado': 'O principal benefício do reconhecimento de padrões para o pensamento humano '
                              'é:',
                 'opcoes': [{'letra': 'A',
                             'texto': 'Facilitar a memorização de fatos.',
                             'correta': False,
                             'racional': 'O foco é na eficiência e na generalização, não na memorização.'},
                            {'letra': 'B',
                             'texto': 'Permitir a detecção de anomalias e erros.',
                             'correta': False,
                             'racional': 'Embora útil, a detecção de anomalias é uma função secundária do '
                                         'reconhecimento de padrões.'},
                            {'letra': 'C',
                             'texto': 'Tornar os problemas mais complexos.',
                             'correta': False,
                             'racional': 'A decomposição é quem trata a complexidade; o padrão traz a '
                                         'eficiência.'},
                            {'letra': 'D',
                             'texto': 'Permitir a generalização de soluções, aumentando a eficiência.',
                             'correta': True,
                             'racional': 'Perfeito! Ao reconhecer padrões, o cérebro não precisa resolver o '
                                         'problema do zero toda vez, o que economiza tempo e recursos '
                                         'cognitivos (generalização).'}]}],
 'abstracao': [{'id': 'q1',
                'categoria': 'Conceitual',
                'enunciado': 'Qual das ações a seguir é o exemplo mais claro de Abstração?',
                'opcoes': [{'letra': 'A',
                            'texto': 'Dividir a avaliação em quatro sub-tópicos menores.',
                            'correta': False,
                            'racional': 'Isso é Decomposição, que é a quebra do problema.'},
                           {'letra': 'B',
                            'texto': 'Usar o mesmo template de feedback para todas as turmas.',
                            'correta': False,
                            'racional': 'Isso é Reconhecimento de Padrões, que foca nas similaridades.'},
                           {'letra': 'C',
                            'texto': 'Criar um "Perfil Padrão do Aluno" com notas médias e objetivos de '
                                     'aprendizagem, ignorando sua cor, idade ou hobbies.',
                            'correta': True,
                            'racional': 'Correto! Abstração envolve criar um modelo genérico (O ALUNO) que '
                                        'representa o essencial, ignorando detalhes irrelevantes (cor, '
                                        'idade, etc.).'},
                           {'letra': 'D',
                            'texto': 'Listar passo a passo como um aluno deve enviar uma tarefa no LMS '
                                     '(Sistema de Gestão de Aprendizagem).',
                            'correta': False,
                            'racional': 'Isso é Pensamento Algorítmico (criação de passos) ou '
                                        'Decomposição.'}]},
               {'id': 'q2',
                'categoria': 'IADES - Adaptada',
                'enunciado': 'Segundo os pilares do Pensamento Computacional (Decomposição, Padrões, '
                             'Abstração e Algoritmos), a Abstração é a ferramenta mental que permite:',
                'opcoes': [{'letra': 'A',
                            'texto': 'A reformulação do problema original em sub-problemas menores e mais '
                                     'tratáveis.',
                            'correta': False,
                            'racional': 'Isso é Decomposição, que é a primeira etapa.'},
                           {'letra': 'B',
                            'texto': 'Focar nas informações relevantes e desconsiderar detalhes irrelevantes '
                                     'ou específicos do contexto.',
                            'correta': True,
                            'racional': 'Correto! Abstração foca no essencial e ignora os detalhes, criando '
                                        'um modelo (a essência) da solução.'},
                           {'letra': 'C',
                            'texto': 'Criar uma sequência lógica e ordenada de passos para resolver o '
                                     'problema.',
                            'correta': False,
                            'racional': 'Isso é Pensamento Algorítmico, que é o último passo.'},
                           {'letra': 'D',
                            'texto': 'Utilizar soluções prévias para resolver novos problemas similares.',
                            'correta': False,
                            'racional': 'Isso é Reconhecimento de Padrões, que é a identificação de '
                                        'similaridades.'}]},
               {'id': 'q3',
                'categoria': 'Modelo Mental',
                'enunciado': 'A criação de um mapa conceitual que representa as interconexões entre '
                             'ideias-chave em uma disciplina, ignorando exemplos práticos específicos, é um '
                             'ato de:',
                'opcoes': [{'letra': 'A',
                            'texto': 'Pensamento Algorítmico.',
                            'correta': False,
                            'racional': 'O foco não é na sequência de passos (Algoritmo).'},
                           {'letra': 'B',
                            'texto': 'Abstração.',
                            'correta': True,
                            'racional': 'Correto! Ao focar apenas nas interconexões e nos conceitos centrais '
                                        '(o essencial) e ignorar os exemplos (o irrelevante), você está '
                                        'abstraindo.'},
                           {'letra': 'C',
                            'texto': 'Decomposição.',
                            'correta': False,
                            'racional': 'Embora haja decomposição na escolha dos conceitos, o ato de '
                                        '*ignorar os exemplos* e criar o mapa é a Abstração.'},
                           {'letra': 'D',
                            'texto': 'Reconhecimento de Padrões.',
                            'correta': False,
                            'racional': 'O Reconhecimento de Padrões é a etapa que precede, identificando as '
                                        'similaridades.'}]},
               {'id': 'q4',
                'categoria': 'Relação entre Pilares',
                'enunciado': 'A Abstração no Pensamento Computacional atua como uma ponte direta entre qual '
                             'dos pilares?',
                'opcoes': [{'letra': 'A',
                            'texto': 'Decomposição e Reconhecimento de Padrões.',
                            'correta': False,
                            'racional': 'Decomposição é a primeira etapa, muito antes da Abstração.'},
                           {'letra': 'B',
                            'texto': 'Reconhecimento de Padrões e Algoritmos.',
                            'correta': True,
                            'racional': 'Exato! O Reconhecimento de Padrões fornece as similaridades, a '
                                        'Abstração usa essas similaridades para criar um modelo único, que, '
                                        'por sua vez, será usado no Algoritmo.'},
                           {'letra': 'C',
                            'texto': 'Abstração e Decomposição.',
                            'correta': False,
                            'racional': 'Abstração e Decomposição não têm essa conexão direta.'},
                           {'letra': 'D',
                            'texto': 'Decomposição e Algoritmos.',
                            'correta': False,
                            'racional': 'Decomposição e Algoritmos são os extremos, com os outros dois '
                                        'pilares entre eles.'}]},
               {'id': 'q5',
                'categoria': 'Utilidade da Abstração',
                'enunciado': 'A Abstração é essencial para a criação de:',
                'opcoes': [{'letra': 'A',
                            'texto': 'Funções e Módulos reutilizáveis.',
                            'correta': True,
                            'racional': 'Correto! Funções e Módulos são a concretização da Abstração, '
                                        'permitindo que o mesmo código/estrutura seja reutilizado em '
                                        'diferentes contextos.'},
                           {'letra': 'B',
                            'texto': 'Listas detalhadas de tarefas.',
                            'correta': False,
                            'racional': 'Isso é o papel da Decomposição.'},
                           {'letra': 'C',
                            'texto': 'Detalhamentos técnicos completos.',
                            'correta': False,
                            'racional': 'A Abstração foca no essencial e ignora os detalhes, portanto, não '
                                        'serve para criar detalhamento.'},
                           {'letra': 'D',
                            'texto': 'Exceções e regras específicas.',
                            'correta': False,
                            'racional': 'Embora a Abstração ajude, o foco principal é na generalização e '
                                        'reutilização.'}]}],
 'algoritmo': [{'id': 'q1',
                'categoria': 'Conceitual',
                'enunciado': 'O que distingue um Algoritmo de um simples conjunto de instruções?',
                'opcoes': [{'letra': 'A',
                            'texto': 'A forma de apresentação das ações, preferencialmente utilizando cores '
                                     'e caixas de texto.',
                            'correta': False,
                            'racional': 'Embora ajude, a utilização de cores não é uma característica '
                                        'definidora do algoritmo.'},
                           {'letra': 'B',
                            'texto': 'O fato de listar todas as ações possíveis que o executor pode tomar, '
                                     'sem necessariamente chegar a um resultado.',
                            'correta': False,
                            'racional': 'Um algoritmo deve ter um fim e dar um resultado, não apenas listar '
                                        'ações.'},
                           {'letra': 'C',
                            'texto': 'A garantia de que os passos são finitos, não ambíguos e produzirão um '
                                     'resultado esperado a partir da entrada.',
                            'correta': True,
                            'racional': 'Correto! Um Algoritmo é uma sequência finita, bem definida e não '
                                        'ambígua de passos para resolver uma classe de problemas e produzir '
                                        'um resultado.'},
                           {'letra': 'D',
                            'texto': 'O foco na identificação de padrões e a simplificação do problema '
                                     'complexo.',
                            'correta': False,
                            'racional': 'Isso se aplica mais a Abstração e Decomposição do que ao Algoritmo '
                                        'em si.'}]},
               {'id': 'q2',
                'categoria': 'Estrutura Algorítmica',
                'enunciado': 'Em um sistema de correção de provas, qual estrutura algorítmica é essencial '
                             'para determinar se um aluno é aprovado ou reprovado?',
                'opcoes': [{'letra': 'A',
                            'texto': 'Laço de Repetição (Loop)',
                            'correta': False,
                            'racional': 'O laço de repetição é usado para executar o mesmo bloco de código '
                                        'várias vezes (ex: somar todas as notas).'},
                           {'letra': 'B',
                            'texto': 'Estrutura Condicional (IF/THEN/ELSE)',
                            'correta': True,
                            'racional': 'Correto! A estrutura condicional (SE a nota for maior que 7, ENTÃO '
                                        'APROVADO) é usada para tomar decisões.'},
                           {'letra': 'C',
                            'texto': 'Variável Array',
                            'correta': False,
                            'racional': 'O array é uma estrutura de dados, não de controle de fluxo de um '
                                        'algoritmo.'},
                           {'letra': 'D',
                            'texto': 'Estrutura de Sequência Simples',
                            'correta': False,
                            'racional': 'Sequência se refere à ordem simples; a Condicional adiciona a '
                                        'lógica de decisão.'}]},
               {'id': 'q3',
                'categoria': 'Aplicação no Cotidiano',
                'enunciado': 'Qual dos seguintes exemplos do cotidiano representa um Algoritmo?',
                'opcoes': [{'letra': 'A',
                            'texto': 'Uma lista de compras para o supermercado.',
                            'correta': False,
                            'racional': 'Uma lista de compras é apenas uma lista de itens (dados), e não um '
                                        'processo com começo, meio e fim definido.'},
                           {'letra': 'B',
                            'texto': 'O mapa da cidade.',
                            'correta': False,
                            'racional': 'Isso é Abstração ou Modelagem, representando a essência do objeto '
                                        '(o Mapa), mas não a sequência de ações.'},
                           {'letra': 'C',
                            'texto': 'Uma receita culinária com passos definidos (ingredientes, sequência de '
                                     'mistura, tempo de cozimento).',
                            'correta': True,
                            'racional': 'Correto! Uma receita culinária é um conjunto finito e ordenado de '
                                        'instruções que, se seguidas corretamente, levam a um resultado '
                                        'previsível.'},
                           {'letra': 'D',
                            'texto': 'A hierarquia de cargos em uma empresa.',
                            'correta': False,
                            'racional': 'Isso está mais relacionado à Decomposição (estrutura de classes) e '
                                        'Abstração (definições).'}]},
               {'id': 'q4',
                'categoria': 'Fase do PC',
                'enunciado': 'Em relação aos pilares do Pensamento Computacional, o Algoritmo é a fase que:',
                'opcoes': [{'letra': 'A',
                            'texto': 'Divide o problema em subproblemas menores.',
                            'correta': False,
                            'racional': 'Isso é o papel da Decomposição.'},
                           {'letra': 'B',
                            'texto': 'Identifica similaridades e repetições na solução.',
                            'correta': False,
                            'racional': 'Isso é o papel do Reconhecimento de Padrões.'},
                           {'letra': 'C',
                            'texto': 'Converte a abstração em uma série de passos lógicos e executáveis.',
                            'correta': True,
                            'racional': 'Correto! O Algoritmo é a concretização da solução. Ele pega o '
                                        'modelo abstrato e o traduz em uma sequência executável de ações.'},
                           {'letra': 'D',
                            'texto': 'Foca apenas nos detalhes cruciais, ignorando o irrelevante.',
                            'correta': False,
                            'racional': 'Isso é o papel da Abstração.'}]},
               {'id': 'q5',
                'categoria': 'Características',
                'enunciado': 'A principal característica que garante a REPLICABILIDADE e a previsibilidade '
                             'de um algoritmo é:',
                'opcoes': [{'letra': 'A',
                            'texto': 'A eficiência na execução (ser rápido).',
                            'correta': False,
                            'racional': 'A eficiência (rapidez) é uma métrica de qualidade, mas não a '
                                        'principal característica de replicabilidade.'},
                           {'letra': 'B',
                            'texto': 'A concisão (ser curto e utilizar poucas linhas de código).',
                            'correta': False,
                            'racional': 'A concisão (ser curto) é desejável, mas a não ambiguidade é '
                                        'crucial.'},
                           {'letra': 'C',
                            'texto': 'A não ambiguidade dos passos e das condições.',
                            'correta': True,
                            'racional': 'Correto! Se os passos não são ambíguos, qualquer pessoa ou máquina '
                                        'que seguir o algoritmo deve chegar exatamente ao mesmo resultado.'},
                           {'letra': 'D',
                            'texto': 'A capacidade de automação por um computador.',
                            'correta': False,
                            'racional': 'Embora a automação seja um resultado, a característica fundamental '
                                        'é a não ambiguidade.'}]}]}
