export type ServiceStatus = "ok" | "degraded";
export type DependencyStatus = "ok" | "error";

export interface HealthzResponse {
  status: "ok";
  service: string;
  version: string;
  request_id: string;
}

export interface DependencyCheckResponse {
  status: DependencyStatus;
}

export interface ReadyzResponse {
  status: ServiceStatus;
  service: string;
  version: string;
  request_id: string;
  checks: Record<string, DependencyCheckResponse>;
}

export interface BootstrapApiStatus {
  apiBaseUrl: string;
  reachable: boolean;
  overallStatus: ServiceStatus | "unreachable";
  summary: string;
  statusCode: number | null;
  checks: Record<string, DependencyCheckResponse>;
  lastCheckedAt: string;
}
