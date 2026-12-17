# Laboratório SOC com Wazuh 5.0
**Wemerson Moreira · Blue Team · 17 de dezembro de 2026**

Implantei o Wazuh em uma máquina virtual no VirtualBox e conectei um agente Windows. Investiguei uma falha de autenticação no Linux, analisei o inventário de vulnerabilidades e testei se os eventos do Windows podiam ser consultados no indexador.

| Investigação | Resultado | Evidências |
|---|---|---|
| Autenticação Linux | Horário e terminal coincidem com atividade de configuração | [SOC-001](SOC-001.md) |
| Coleta Windows | 253 eventos locais, entrega ao indexador em aberto | [SOC-002](SOC-002.md) |
| Vulnerabilidades | 97 CVEs críticas distintas na exportação | [Triagem](Vulnerabilidades.md) |

## O que aprendi

Um agente conectado pode fornecer inventário sem que os eventos apareçam na pesquisa. Separei os testes de conectividade, coleta e indexação para evitar atribuir uma falha ao componente errado. Também comparei horários em UTC e no fuso de Fortaleza para correlacionar uma ocorrência registrada por duas fontes.

## Escopo e privacidade

A versão 1.0 encerra a implantação e a análise inicial. A correção de vulnerabilidades e a validação de entrega do Windows permanecem abertas. Os resultados são resumos de laboratório. Omiti credenciais, IPs, nomes de máquinas, imagens do console e registros brutos.
