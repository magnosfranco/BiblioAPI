# Evidência — revisão por agente (RM8)

| Campo | Valor |
| :--- | :--- |
| Data | 2026-11-30 |
| Revisor | `spec-reviewer` (`.cursor/agents/spec-reviewer.md`) |
| Regra dos próximos PRs | `.cursor/rules/revisao-pr-rm8.mdc` (PR #20, `e4304aa`) |
| Estado | Em evolução. A amostra mínima já tem resposta. Cada PR novo soma um fio. |

O agente publica um comentário no PR e para. Magno responde cada comentário. Bloqueio vira issue nova. O requisito não se encerra na amostra.

## Amostra

| PR | Veredito | Comentário | Resposta humana |
| :--- | :--- | :--- | :--- |
| [#10](https://github.com/magnosfranco/BiblioAPI/pull/10) empréstimos | LGTM | [comentário](https://github.com/magnosfranco/BiblioAPI/pull/10#issuecomment-7117264860) | «de acordo, sem bloqueio» |
| [#13](https://github.com/magnosfranco/BiblioAPI/pull/13) MCP próprio | LGTM | [comentário](https://github.com/magnosfranco/BiblioAPI/pull/13#issuecomment-7117266212) | «de acordo, sem bloqueio» |
| [#17](https://github.com/magnosfranco/BiblioAPI/pull/17) recomendações | LGTM condicional | [comentário](https://github.com/magnosfranco/BiblioAPI/pull/17#issuecomment-7117267783) | «de acordo»; correção: a sugestão entrou no PR #19, não no #20 |
| [#20](https://github.com/magnosfranco/BiblioAPI/pull/20) regra do RM8 | LGTM | [comentário](https://github.com/magnosfranco/BiblioAPI/pull/20#issuecomment-7117293685) | «de acordo», merge `e4304aa` |
| [#22](https://github.com/magnosfranco/BiblioAPI/pull/22) provas desta fase | LGTM | [comentário](https://github.com/magnosfranco/BiblioAPI/pull/22#issuecomment-7117749154) | «de acordo», merge `95967de` |
| [#24](https://github.com/magnosfranco/BiblioAPI/pull/24) threat model | LGTM | [comentário](https://github.com/magnosfranco/BiblioAPI/pull/24#issuecomment-7146868305) | «Aprovado!», merge `1bc18b8` |
| [#26](https://github.com/magnosfranco/BiblioAPI/pull/26) CI v3 e relatório | LGTM | [comentário](https://github.com/magnosfranco/BiblioAPI/pull/26#issuecomment-7147059069) | «De acordo», merge `ed0d28b` |
| [#30](https://github.com/magnosfranco/BiblioAPI/pull/30) relatório do pytest | LGTM | [comentário](https://github.com/magnosfranco/BiblioAPI/pull/30#issuecomment-7294894723) | «approved», merge `657110e` |
| [#28](https://github.com/magnosfranco/BiblioAPI/pull/28) handoff P1 | LGTM | [comentário](https://github.com/magnosfranco/BiblioAPI/pull/28#issuecomment-7147402500) | «approved!!», [resposta](https://github.com/magnosfranco/BiblioAPI/pull/28#issuecomment-7362957533) em 2026-12-02 |
| [#31](https://github.com/magnosfranco/BiblioAPI/pull/31) HTML do pytest | LGTM | [comentário](https://github.com/magnosfranco/BiblioAPI/pull/31#issuecomment-7295044075) | «approved!», merge `df1d450` |

A sugestão do #17 (modelo `qwen2.5:7b` e timeout de 2 s) foi tratada no PR #19. O #17 não reabre. O #22 e o #28 também tiveram a segunda mensagem. A amostra não encerra o requisito: o próximo PR entra na tabela.
