var cancellable = function(generator) {
    let cancelled = false;
    let settled = false;
    let version = 0;
    let resolvePromise,rejectPromise;
    const promise = new Promise((resolve,reject) => {
        resolvePromise = resolve;
        rejectPromise = reject;
    });
    const settle = (success,value) => {
        if(settled) return;
        settled = true;
        (success ? resolvePromise : rejectPromise)(value);
    };
    const run = result => {
        if(settled) return;
        if(result.done) {
            settle(true,result.value);
            return;
        }
        const current = version;
        Promise.resolve(result.value).then(
            value => {
                if(!settled && current === version) {
                    try {
                        run(generator.next(value));
                    } catch(error) {
                        settle(false,error);
                    }
                }
            },
            error => {
                if(!settled && current === version) {
                    try {
                        run(generator.throw(error));
                    } catch(err) {
                        settle(false,err);
                    }
                }
            }
        );
    };
    try {
        run(generator.next());
    } catch(error) {
        settle(false,error);
    }
    const cancel = () => {
        if(settled || cancelled) return;
        cancelled = true;
        version++;
        try {
            run(generator.throw("Cancelled"));
        } catch(error) {
            settle(false,error);
        }
    };
    return [cancel,promise];
};