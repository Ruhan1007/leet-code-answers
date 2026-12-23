class EventEmitter {
    constructor() {
        this.events = new Map();
    }
    subscribe(event, cb) {
        if(!this.events.has(event)) this.events.set(event,[]);
        const callbacks = this.events.get(event);
        callbacks.push(cb);
        return {
            unsubscribe: () => {
                const index = callbacks.indexOf(cb);
                if(index !== -1) callbacks.splice(index,1);
                if(callbacks.length === 0) this.events.delete(event);
            }
        };
    }
    emit(event, args = []) {
        if(!this.events.has(event)) return [];
        return this.events.get(event).map(cb => cb(...args));
    }
}