import { useQuery } from "@tanstack/react-query";
import { apiClient } from "../../lib/apiClient";

export function useDashboardSummary() {
  return useQuery({
    queryKey: ["dashboard", "summary"],
    queryFn: () => apiClient.get("/dashboard/summary"),
  });
}
