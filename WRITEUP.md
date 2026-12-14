# Deployment Architecture Analysis: Article CMS

## 1. Analyze, choose, and justify the appropriate deployment option

The Article CMS is a Python/Flask application using Azure SQL Database,
Azure Blob Storage, and Microsoft Entra ID authentication.

Two deployment options have been evaluated: Azure Virtual Machines (VMs)
and Azure App Service.

### Cost

- **Virtual Machine:** Infrastructure costs depend on VM size, storage,
  networking, and operating time. Additional effort is required for
  operating system maintenance, security updates, and application management.

- **App Service:** Offers managed hosting with predictable pricing tiers,
  including a free tier for development. It reduces infrastructure
  administration costs, although production requirements may necessitate
  paid plans.

### Scalability

- **Virtual Machine:** Scaling generally requires additional infrastructure
  configuration, such as load balancing and Virtual Machine Scale Sets.

- **App Service:** Supports vertical and horizontal scaling through its
  service plans, simplifying capacity management as application demand
  increases.

### Availability

- **Virtual Machine:** High availability requires additional configuration,
  potentially involving multiple VMs, availability zones, and load balancing.

- **App Service:** Provides managed infrastructure and supports availability
  features depending on the selected service plan. Production resilience
  still requires appropriate configuration and service-tier selection.

### Deployment and Maintenance Workflow

- **Virtual Machine:** Provides full operating system control, allowing
  custom software and driver installation. However, developers must manage
  system updates, security, application hosting, and monitoring.

- **App Service:** Supports Python applications and GitHub-based deployment
  while reducing infrastructure maintenance. However, operating system
  access and customization are more restricted.

### Selected Solution: Azure App Service

Azure App Service is the preferred deployment option for the Article CMS.

The application is a relatively lightweight Flask web application that
does not inherently require dedicated server infrastructure.

App Service offers a favorable balance of operational simplicity,
scalability, availability options, and maintenance effort.

Its integration with GitHub also supports a reproducible deployment workflow.

**Technical consideration:** The application uses `pyodbc` to connect to
Azure SQL Database. Compatibility with the Microsoft ODBC Driver for SQL
Server must be verified in the selected Linux App Service environment
before deployment.

For production use, additional considerations include HTTPS enforcement,
secure credential management, database connectivity, monitoring, and an
appropriate App Service pricing tier.

## 2. Assess application changes that would change the decision

A Virtual Machine would become preferable if the application required:

- Operating system customization or software dependencies unsupported
  by App Service.
- Specialized drivers or services that cannot be accommodated within
  the managed hosting environment.
- Greater control over networking, application hosting, or server
  configuration.
- Infrastructure requirements that justify dedicated VM management.

Conversely, increasing application traffic alone would not necessarily
justify migrating to VMs, since App Service supports scaling.

**Conclusion:** Azure App Service is the preferred architecture for the
current Article CMS requirements, subject to deployment compatibility
verification. A Virtual Machine remains a valid alternative if future
technical constraints require greater infrastructure control.