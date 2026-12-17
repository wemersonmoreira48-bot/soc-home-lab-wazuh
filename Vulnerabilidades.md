# Triagem de vulnerabilidades · 17/12/2026

O painel geral exibiu 3.012 registros. A exportação filtrada por Critical contém 97 linhas e 97 identificadores CVE distintos. A classificação é a do scanner. A análise não demonstrou exploração.

| Produto | Achados críticos | Participação |
|---|---:|---:|
| Windows 10 Pro | 96 | 98,97% |
| Steam | 1 | 1,03% |

## Decisões

1. Windows — O Windows Update informou fim de suporte. Mantive o Windows 10 no laboratório e registrei o risco em aberto. Recomendo verificar a cobertura de correções, restringir a exposição da VM e manter cópias de segurança.
2. Steam — Conferir a versão efetiva do cliente e a aplicabilidade do alerta antes de classificar o achado como falso positivo.
3. Reavaliação — Repetir a exportação com o mesmo agente e severidade. Comparar os conjuntos de identificadores para distinguir achados persistentes, removidos e novos. Não há redução comprovada nesta versão.

## Como reproduzir a contagem

Execute o script com uma cópia privada da exportação do inventário. Ele exibe somente totais por produto.

```sh
python resumo.py inventario.csv
```
