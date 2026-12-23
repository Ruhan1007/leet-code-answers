var promiseAll = function(functions) {
    return new Promise((resolve,reject) => {
        const results = new Array(functions.length);
        let completed = 0;
        functions.forEach((fn,i) => {
            Promise.resolve().then(fn).then(value => {
                results[i] = value;
                completed++;
                if(completed === functions.length) resolve(results);
            }).catch(reject);
        });
    });
};