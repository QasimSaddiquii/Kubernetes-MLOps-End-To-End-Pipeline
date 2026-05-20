resource "minikube_cluster" "my_cluster" {
  driver       = "docker"
  cluster_name = "mlops-minikube"
  cpus         = 4
  memory       = "8192"
  
  # 15 minutes = 900 seconds (Bina quotes ke number likhna hai)
  wait_timeout = 900 

  addons = [
    "ingress",
    "dashboard"
  ]
}
