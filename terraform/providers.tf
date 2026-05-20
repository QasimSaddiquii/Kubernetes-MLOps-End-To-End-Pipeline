terraform {
  required_providers {
    minikube = {
      source  = "scott-the-programmer/minikube"
      version = "0.3.0"
    }
  }
}

provider "minikube" {
  kubernetes_version = "v1.30.0"
}
