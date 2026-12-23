var checkIfInstanceOf = function(obj, classFunction) {
    if (obj == null || typeof classFunction !== 'function') return false;
    try {
        return Object(obj) instanceof classFunction;
    } catch {
        return false;
    }
};