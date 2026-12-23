Function.prototype.callPolyfill = function(context, ...args) {
    const fn = this;
    const key = Symbol();
    context[key] = fn;
    const result = context[key](...args);
    delete context[key];
    return result;
};