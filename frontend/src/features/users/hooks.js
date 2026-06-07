import { useMutation } from "@tanstack/react-query";
import { apiClient } from "../../lib/apiClient";

export function useUpdateProfile() {
  return useMutation({
    mutationFn: (input) => apiClient.patch("/users/me", input),
  });
}
