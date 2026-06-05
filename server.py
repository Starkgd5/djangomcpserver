from typing import Annotated

import requests
from fastapi import Depends
from fastmcp import FastMCP
from fastmcp.server.auth import BearerAuthProvider
from fastmcp.server.dependencies import get_access_token
from pydantic import Field

# Corrigido: verificar se o arquivo existe e ler corretamente
try:
    with open("public.pem", "r") as public_key_file:  # Nome correto do arquivo
        PUBLIC_KEY = public_key_file.read()
except FileNotFoundError:
    print("AVISO: public.pem não encontrado. Usando chave de exemplo.")
    # Para desenvolvimento, você pode usar uma chave temporária
    PUBLIC_KEY = "-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEA...\n-----END PUBLIC KEY-----"

# Configurar autenticação Bearer
auth = BearerAuthProvider(
    public_key=PUBLIC_KEY,
    token_dependency=Annotated[str, Depends(get_access_token)]
)

# Criar instância do FastMCP
mcp = FastMCP(
    name='github-tools',
    auth=auth
)


@mcp.tool
def github_issue_tool(
    owner: Annotated[str, Field(description="Proprietário do repositório GitHub")],
    repo: Annotated[str, Field(description="Nome do repositório")],
) -> str:
    """
    Buscar 5 ultimas issues de um repositório no GitHub
    """

    url = f'https://api.github.com/repos/{owner}/{repo}/issues'
    response = requests.get(url)
    issues = response.json()
    ultimas_5_issues = "/n".join(
        [f"- {issue['title']}" for issue in issues[:5]])
    return ultimas_5_issues

# Você pode adicionar mais ferramentas conforme necessário


@mcp.tool
def search_github_repos(
    query: Annotated[str, Field(description="Termo de busca para repositórios")],
    limit: Annotated[int, Field(
        description="Número máximo de resultados")] = 10
) -> str:
    """Busca repositórios no GitHub"""
    return f"Buscando repositórios com query: '{query}' (limite: {limit})"


# Para rodar o servidor (se necessário como script principal)
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("server:app", host="127.0.0.1", port=8000, reload=True)
