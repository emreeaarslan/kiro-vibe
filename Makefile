.PHONY: compose-up compose-down test logs k8s-build k8s-apply k8s-status k8s-forward

compose-up:
	docker compose up -d --build

compose-down:
	docker compose down

test:
	curl -fsS http://localhost:8080/health || exit 1

logs:
	docker compose logs -f web

# --- Kubernetes (Minikube) ---

k8s-build:
	eval $$(minikube docker-env) && docker build -t demo-devops-service:latest ./demo-devops-service

k8s-apply:
	kubectl apply -f k8s/namespace.yaml
	kubectl apply -f k8s/deployment.yaml
	kubectl apply -f k8s/service.yaml
	-kubectl apply -f k8s/pdb.yaml
	-kubectl apply -f k8s/hpa.yaml

k8s-status:
	kubectl -n demo get pods,svc,hpa

k8s-forward:
	kubectl -n demo port-forward svc/demo-devops-service 8080:80
