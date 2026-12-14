# Deployment Architecture Analysis: Article CMS

## 1. Analyze, choose, and justify the appropriate deployment option

The Article CMS is a Python/Flask web application that uses Azure SQL
Database for structured data, Azure Blob Storage for images, and Microsoft
Entra ID for user authentication.

Two deployment options have been evaluated: Azure Virtual Machines (VMs)
and Azure App Service.

The assessment considers the application's technical requirements,
expected operational workload, security, scalability, availability,
and long-term maintenance.

### Cost

- **Virtual Machine:** Running the CMS on a VM requires paying for compute
  resources, disks, and potentially additional networking services.
  Operating system maintenance, security patching, and application
  administration introduce further operational costs.

- **App Service:** Provides managed hosting with pricing based on the
  selected service plan. Its free tier is suitable for limited development
  and testing, while production deployments generally require a paid tier.
  Reduced infrastructure administration can lower operational costs.

- **Application-specific consideration:** The CMS is a relatively simple
  web application without demonstrated high computing requirements.
  Azure SQL Database and Blob Storage are required regardless of the
  hosting option, so their costs do not significantly influence the
  comparison between VM and App Service.

### Scalability

- **Virtual Machine:** Scaling requires additional configuration,
  potentially including Virtual Machine Scale Sets and load balancing.
  This provides flexibility but increases infrastructure complexity.

- **App Service:** Supports vertical and horizontal scaling, subject
  to the selected pricing tier. This allows the application to respond
  to increasing demand without directly managing additional servers.

- **Application-specific consideration:** The CMS stores article images
  in Azure Blob Storage rather than on the application server. This
  separates image storage from application computing resources and
  facilitates independent scaling. Database performance and connection
  capacity must also be considered as usage increases.

### Availability

- **Virtual Machine:** A single VM represents a potential single point
  of failure. Higher availability requires additional infrastructure,
  such as multiple instances, availability zones, and load balancing.

- **App Service:** Provides managed hosting infrastructure with
  availability capabilities depending on the selected service plan.
  Production resilience may require multiple instances, appropriate
  regional configuration, and additional recovery mechanisms.

- **Application-specific consideration:** The CMS depends on three
  principal services: application hosting, Azure SQL Database, and
  Azure Blob Storage. Application availability alone does not guarantee
  service continuity. Database availability, storage redundancy, and
  recovery procedures must also be considered.

### Deployment and Maintenance Workflow

- **Virtual Machine:** Provides full operating system control, allowing
  custom software, libraries, and database drivers to be installed.
  However, the development team must manage operating system updates,
  security, application hosting, deployment, and monitoring.

- **App Service:** Supports Python applications and GitHub-based
  deployment workflows. Azure manages much of the underlying
  infrastructure, reducing maintenance effort. However, operating
  system customization and dependency installation are more restricted.

- **Application-specific consideration:** The CMS already uses GitHub
  for source control and can benefit from automated deployment.
  However, its SQLAlchemy database connection uses pyodbc, which
  depends on a compatible Microsoft SQL Server ODBC driver.
  Driver availability and configuration must be verified in the
  selected hosting environment.

### Selected Solution: Azure App Service

Azure App Service is the preferred deployment option for the Article CMS.

The application follows a conventional Flask web architecture and
does not currently demonstrate requirements for dedicated computing
infrastructure or extensive operating system customization.

App Service provides several advantages for this application:

- Reduced infrastructure administration and maintenance.
- Integration with GitHub-based deployment workflows.
- Scaling options suitable for potential application growth.
- Managed hosting capabilities that simplify routine operations.
- Less responsibility for operating system maintenance and patching.

The principal technical risk concerns compatibility with the Microsoft
ODBC Driver for SQL Server. The application currently uses pyodbc, and
the required driver must be available and correctly configured in the
Linux App Service environment.

This compatibility requirement must be verified before considering
the deployment architecture fully validated.

For a production deployment, additional measures would include:

- Enforcing HTTPS and secure session management.
- Protecting credentials through environment variables or Azure Key Vault.
- Configuring encrypted Azure SQL connections and appropriate firewall rules.
- Applying least-privilege access to Azure resources.
- Monitoring application errors, authentication events, and performance.
- Selecting an App Service tier appropriate to availability and workload
  requirements.
- Establishing backup and recovery procedures.

## 2. Assess application changes that would change the decision

Although App Service is the preferred option, several changes in
application requirements could justify selecting a Virtual Machine.

### Operating System and Dependency Requirements

If the CMS required specialized software, system-level configuration,
or database drivers that could not be supported within App Service,
a VM would provide the necessary operating system control.

The existing pyodbc dependency is therefore an important compatibility
checkpoint. However, its presence alone does not justify choosing a VM.

### Application Architecture

If the CMS evolved into an application requiring tightly integrated
background services, specialized processing software, or operating
system capabilities unavailable through managed hosting, a VM could
become more appropriate.

### Infrastructure and Network Control

A VM could be preferable if the application required specific network
configurations, custom server software, or infrastructure controls that
could not be implemented through App Service and its supported
networking features.

### Performance and Operational Requirements

If measured workloads demonstrated requirements that App Service could
not satisfy economically or technically, VM-based infrastructure could
be reconsidered.

However, increasing traffic alone would not justify migrating to VMs,
since App Service already supports scaling.

### Conclusion

Azure App Service offers the most appropriate balance of operational
simplicity, scalability, maintainability, and deployment flexibility
for the current Article CMS.

This decision remains conditional on verifying database driver
compatibility and selecting suitable production configurations.

A Virtual Machine would become preferable if future requirements
demanded greater operating system control or capabilities unavailable
within the managed hosting environment.