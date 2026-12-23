var debounce = function(fn, t) {
    let timer;
    return function(...args) {
        clearTimeout(timer);
        const context = this;
        timer = setTimeout(() => {
            fn.apply(context, args);
        }, t);
    };
};