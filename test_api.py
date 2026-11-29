import requests
import time

# URL da API que vamos testar (pública e gratuita)
base_url = "https://jsonplaceholder.typicode.com"

print("=" * 40)
print("TESTES DE API - QUALIDADE DE SOFTWARE")
print("=" * 40)

# 1. Teste de conexão
print("\n1. Testando conexão...")
resposta = requests.get(f"{base_url}/posts")
if resposta.status_code == 200:
    print("   Conexão OK")
else:
    print(f"   Erro: {resposta.status_code}")

# 2. Listar todos os posts
print("\n2. Buscando lista de posts...")
resposta = requests.get(f"{base_url}/posts")
posts = resposta.json()
print(f"   Total de posts encontrados: {len(posts)}")

# 3. Buscar um post específico
print("\n3. Buscando post com ID = 1...")
resposta = requests.get(f"{base_url}/posts/1")
post = resposta.json()
print(f"   Título: {post['title']}")
print(f"   Conteúdo: {post['body'][:50]}...")

# 4. Criar um novo post
print("\n4. Criando um novo post...")
novo_post = {
    "title": "Meu post de teste",
    "body": "Este é o conteúdo do post criado durante o teste",
    "userId": 1
}
resposta = requests.post(f"{base_url}/posts", json=novo_post)
resultado = resposta.json()
print(f"   Post criado com ID: {resultado['id']}")
print(f"   Status da criação: {resposta.status_code}")

# 5. Atualizar um post
print("\n5. Atualizando o post com ID = 1...")
post_atualizado = {
    "id": 1,
    "title": "Título modificado no teste",
    "body": "Conteúdo modificado",
    "userId": 1
}
resposta = requests.put(f"{base_url}/posts/1", json=post_atualizado)
print(f"   Status da atualização: {resposta.status_code}")

# 6. Deletar um post
print("\n6. Deletando o post com ID = 1...")
resposta = requests.delete(f"{base_url}/posts/1")
print(f"   Status da exclusão: {resposta.status_code}")

# 7. Teste de tempo de resposta
print("\n7. Medindo tempo de resposta...")
inicio = time.time()
requests.get(f"{base_url}/posts/1")
fim = time.time()
tempo = fim - inicio
print(f"   Tempo de resposta: {tempo:.3f} segundos")
if tempo < 1:
    print("   Performance: boa (menos de 1 segundo)")
else:
    print("   Performance: lenta")

# 8. Teste negativo - dados faltando
print("\n8. Testando envio de dados incompletos...")
post_incompleto = {"title": "Só título sem conteúdo"}
resposta = requests.post(f"{base_url}/posts", json=post_incompleto)
print(f"   Status code retornado: {resposta.status_code}")
print("   A API aceitou mesmo com dados faltando (comportamento esperado)")

print("\n" + "=" * 40)
print("FIM DOS TESTES")
print("=" * 40)
