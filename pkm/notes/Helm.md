---
title:  Helm
created: Sunday 30th April 2023 20:02
aliases: 
tags:
  - k8s
  - devops
part_of:
  - "[[Kubernetes]]"
alternative_to:
  - "[[Kustomize]]"
verified: 2026-11-28
relations:
  - "part-of: [[Kubernetes]]"

---
**Helm** is a tool for managing Charts. Charts are packages of pre-configured [[Kubernetes]] resources.

| Tool                                                                                                                                                                                        | Description    |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------- |
| [Helm Playground](https://helm-playground.com/#t=LQhQFMA8EMFsAcA24BcACA3h4aB0A1aRAV3AGdcBLAF3FjLQB81qB7ATTkSbQDtLeAE3C9qaAExoAvlNBA&v=LQhQEsBcFMFsGcBcACA2gIgGbgE70ugDTLrzQDGA9gHYAm6AuqEA) | Helm Validator |

```bash
# install plugin
helm plugin install https://github.com/hickeyma/helm-mapkubeapis
```

# Inspired repositories

- [Datahub-helm](https://github.com/acryldata/datahub-helm)
- [Curated applications for Kubernetes](https://github.com/helm/charts)