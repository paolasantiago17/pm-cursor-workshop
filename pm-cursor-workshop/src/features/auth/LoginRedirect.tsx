/**
 * WKT-103: Fix login redirect — medium complexity, in progress.
 */
import React, { useEffect } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";

export function LoginRedirect() {
  const navigate = useNavigate();
  const [params] = useSearchParams();
  const returnTo = params.get("returnTo") ?? "/dashboard";

  useEffect(() => {
    const token = sessionStorage.getItem("auth_token");
    if (token) {
      navigate(returnTo, { replace: true });
    } else {
      navigate(`/login?returnTo=${encodeURIComponent(returnTo)}`, { replace: true });
    }
  }, [navigate, returnTo]);

  return <p className="login-redirect-loading">Redirecting…</p>;
}

export default LoginRedirect;
