// Run in DevTools on the opt-in diagnostics URL, in a normal browser.
(() => {
    const probe = window.__cwRuntimeDiagnostics;
    if (!probe?.simulation || !probe.performance) throw Error('Open the runtimeDiagnostics=1 URL first');
    if (window.cwBackgroundFinish) throw Error('A background check is already running');
    const observations = [], errors = [];
    const capture = (kind) => observations.push({kind, utc: new Date().toISOString(),
        monotonic_ms: performance.now(), visibility: document.visibilityState,
        performance: probe.performance(), simulation: probe.simulation()});
    const visibility = () => capture('visibilitychange');
    const error = e => errors.push(String(e.message || e.reason || e.type));
    document.addEventListener('visibilitychange', visibility);
    window.addEventListener('error', error);
    window.addEventListener('unhandledrejection', error);
    capture('start');
    const timer = setInterval(() => capture('sample'), 1000);
    window.cwBackgroundFinish = () => {
        clearInterval(timer);
        document.removeEventListener('visibilitychange', visibility);
        window.removeEventListener('error', error);
        window.removeEventListener('unhandledrejection', error);
        capture('finish');
        const report = {method: 'manual-native', user_agent: navigator.userAgent,
            version: probe.simulation().version, observations, errors};
        const url = URL.createObjectURL(new Blob([JSON.stringify(report, null, 2)], {type:'application/json'}));
        const link = document.createElement('a');
        link.href = url;
        link.download = `background-manual-v${report.version}-${new Date().toISOString().replace(/[:.]/g,'-')}.json`;
        link.click();
        setTimeout(() => URL.revokeObjectURL(url), 1000);
        delete window.cwBackgroundFinish;
        console.log('Background report exported', report);
    };
    console.log('Recording started. Enable performance before starting; perform both native transitions, then call cwBackgroundFinish().');
})();
