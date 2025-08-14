up:       ## Levanta el stack
	docker compose up -d --build
down:     ## Detiene y elimina
	docker compose down
logs:     ## Logs en vivo
	docker compose logs -f --tail=200
ps:       ## Estado
	docker compose ps
migrate:  ## placeholder para E4 (Alembic)
	@echo "pendiente E4"
seed:     ## placeholder para E11
	@echo "pendiente E11"
test:     ## placeholder E12
	@echo "pendiente E12"
