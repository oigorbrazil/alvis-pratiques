"""Alvis Pratiques: choose just the relevant workflow locally, before dispatch."""
import re
import unicodedata

LABELS = {"fast": "Rápido", "standard": "Inteligente", "rigorous": "Rigoroso"}
RISK = r"\b(migr\w*|banco de dados|producao|deploy|credenciais|autentic\w*|seguranca|permiss\w*|exclu\w*|apag\w*|pagamento\w*|database|security|delete)\b"
BUG = r"\b(corrij\w*|corrig\w*|erro\w*|bug\w*|trav\w*|falh\w*|regress\w*|nao funciona|fix|debug\w*|broken)\b"
VISUAL = r"\b(tela\w*|layout|interface|visual|janela\w*|botao|botoes|fonte\w*|cores|dashboard|ui|css|formulario|screen|sidebar)\b"
CHANGE = r"\b(implement\w*|cri[ae]\w*|refator\w*|altere|adicione|integre|desenvolv\w*|build|create|add|refactor|atualize|ajuste)\b"
REVIEW = r"\b(revis\w*|review|feedback|audite|avali\w*)\b"


def normalize(text):
    return "".join(c for c in unicodedata.normalize("NFKD", text.casefold()) if not unicodedata.combining(c))


def select(mode, prompt):
    if mode in ("fast", "rigorous"):
        return mode
    text = normalize(prompt)
    if re.search(RISK, text) or len(re.findall(r"(?m)^\s*(?:[-*]|\d+[.)])\s+", text)) >= 4:
        return "rigorous"
    if len(text) > 320 or any(re.search(pattern, text) for pattern in (BUG, VISUAL, CHANGE, REVIEW)):
        return "standard"
    return "fast"


def guidance(mode, prompt, private=False):
    level = select(mode, prompt)
    text = normalize(prompt)
    lines = ["Alvis Pratiques · " + LABELS[level] + ". Respeite o escopo e as permissões. "
             "Confira o resultado antes de afirmar sucesso e indique o que não verificou."]
    if level == "fast":
        lines.append("Resolva diretamente e use a verificação mínima pertinente.")
    else:
        lines.append("Confira contexto, preferências e decisões relevantes. Em retomadas, valide o estado atual e continue do primeiro passo pendente.")
        if re.search(CHANGE, text) or level == "rigorous":
            lines.append("Defina o resultado esperado, esclareça só ambiguidades decisivas e divida mudanças em passos verificáveis. "
                         "Para código, se possível mostre o teste falhando, implemente o mínimo e rode de novo.")
        if re.search(REVIEW, text):
            lines.append("Confronte sugestões com evidências antes de aceitar. Priorize defeitos reproduzíveis e cite arquivo e linha quando houver.")
        if level == "rigorous":
            lines.append("Confira riscos, isolamento existente e reversão antes de alterar. Preserve trabalho local. "
                         "Só delegue se autorizado, com escopos independentes e revisão da integração. "
                         "Confira requisitos e qualidade separadamente, execute os testes relevantes e leia as falhas. "
                         "Sem autorização, não faça commit, push ou publicação externa.")
        if re.search(r"\b(skill\w*|pratiques)\b", text):
            lines.append("Teste as instruções com exemplos que falhavam antes e casos em que elas não devem entrar.")
        if re.search(r"\b(instalador|empacot\w*|release)\b", text):
            lines.append("Ao gerar versões do Alvis, use o fluxo oficial com limpeza após sucesso. Preserve fontes e dados.")
        lines.append("Revise o resultado contra o pedido e corrija regressões antes de concluir.")
    if re.search(BUG, text):
        lines.append("Antes de corrigir, reproduza a falha, localize a causa com evidências e valide a regressão.")
    if re.search(VISUAL, text):
        lines.append("Em mudanças visuais, inspecione a interface ou captura em janela ampla e estreita quando possível.")
    if not private and level != "fast":
        lines.append("No campo decisions do checkpoint, registre apenas preferências explícitas duráveis e soluções verificadas reutilizáveis, sem segredos.")
    return " ".join(lines)
